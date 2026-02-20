import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class SKv3_1(Channel):
    def __init__(self, name=None):
        # Mandatory for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gSKv3_1bar": 0.00001,  # S/cm2
            "ek": -85.0            # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0
        }
        
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params):
        # m gating logic: rates()
        m_inf = 1.0 / (1.0 + jnp.exp((v - 18.7) / -9.7))
        # Note: 0.2 * 20.0 = 4.0
        m_tau = 4.0 / (1.0 + jnp.exp((v + 46.56) / -44.14))
        
        # Convert Inf/Tau to Alpha/Beta for solver
        m_alpha = m_inf / m_tau
        m_beta = (1.0 - m_inf) / m_tau
        
        # Exponential Euler update
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha, m_beta)
        
        return {"m": new_m}

    def compute_current(self, states, v, params):
        # BREAKPOINT: ik = gSKv3_1bar * m * (v - ek)
        g_skv = params["gSKv3_1bar"] * states["m"]
        return g_skv * (v - params["ek"])

    def init_state(self, v, params):
        """Steady-state initialization."""
        m_inf = 1.0 / (1.0 + jnp.exp((v - 18.7) / -9.7))
        return {"m": m_inf}
