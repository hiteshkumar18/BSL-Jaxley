import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class Ih(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gIhbar": 0.00001,  # S/cm2
            "ehcn": -45.0       # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0
        }
        
        # Current name as defined in the SUFFIX block
        self.current_name = "ihcn"

    def update_states(self, states, delta_t, v, params):
        # Singularity protection for v = -154.9
        v_safe = jnp.where(v == -154.9, v + 0.0001, v)
        
        # m gating logic: rates()
        m_alpha = 0.001 * 6.43 * (v_safe + 154.9) / (jnp.exp((v_safe + 154.9) / 11.9) - 1.0)
        m_beta  = 0.001 * 193.0 * jnp.exp(v_safe / 33.1)
        
        # Exponential Euler update
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha, m_beta)
        
        return {"m": new_m}

    def compute_current(self, states, v, params):
        # BREAKPOINT: ihcn = gIhbar * m * (v - ehcn)
        gIh = params["gIhbar"] * states["m"]
        return gIh * (v - params["ehcn"])

    def init_state(self, v, params):
        """Used by cell.initialize_states() to set steady-state values."""
        v_safe = jnp.where(v == -154.9, v + 0.0001, v)
        
        m_alpha = 0.001 * 6.43 * (v_safe + 154.9) / (jnp.exp((v_safe + 154.9) / 11.9) - 1.0)
        m_beta  = 0.001 * 193.0 * jnp.exp(v_safe / 33.1)
        
        return {"m": m_alpha / (m_alpha + m_beta)}
