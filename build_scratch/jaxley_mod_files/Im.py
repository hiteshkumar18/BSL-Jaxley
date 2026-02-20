import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class Im(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gImbar": 0.00001,  # S/cm2
            "ek": -85.0        # mV (Typical K+ reversal potential)
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0
        }
        
        # Current name as defined in the SUFFIX block
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params):
        # Q10 Temperature scaling: qt = 2.3^((34-21)/10)
        qt = 2.3**(13.0 / 10.0)
        
        # m gating logic: rates()
        # NOTE: 0.04 * 2.5 = 0.1
        m_alpha = 3.3e-3 * jnp.exp(0.1 * (v + 35.0))
        m_beta  = 3.3e-3 * jnp.exp(-0.1 * (v + 35.0))
        
        # Correct for temperature on the time constant (tau = 1 / (alpha + beta) / qt)
        # In Jaxley, we apply the scaling to the rates directly:
        m_alpha_scaled = m_alpha * qt
        m_beta_scaled = m_beta * qt
        
        # Exponential Euler update
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha_scaled, m_beta_scaled)
        
        return {"m": new_m}

    def compute_current(self, states, v, params):
        # BREAKPOINT: ik = gImbar * m * (v - ek)
        gIm = params["gImbar"] * states["m"]
        return gIm * (v - params["ek"])

    def init_state(self, v, params):
        """Used by cell.initialize_states() to set steady-state values."""
        m_alpha = 3.3e-3 * jnp.exp(0.1 * (v + 35.0))
        m_beta  = 3.3e-3 * jnp.exp(-0.1 * (v + 35.0))
        
        return {"m": m_alpha / (m_alpha + m_beta)}
