import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class K_Tst(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gK_Tstbar": 0.00001,  # S/cm2
            "ek": -85.0            # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params):
        # Q10 Temperature scaling: qt = 2.3^((34-21)/10)
        qt = 2.3**(13.0 / 10.0)
        
        # Junction potential shift: v = v + 10
        v_shifted = v + 10.0
        
        # m gating logic
        m_inf = 1.0 / (1.0 + jnp.exp(-(v_shifted + 0.0) / 19.0))
        m_tau = (0.34 + 0.92 * jnp.exp(-((v_shifted + 71.0) / 59.0)**2)) / qt
        
        # h gating logic
        h_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 66.0) / 10.0))
        h_tau = (8.0 + 49.0 * jnp.exp(-((v_shifted + 73.0) / 23.0)**2)) / qt
        
        # Convert Inf/Tau to Alpha/Beta for Jaxley's exponential Euler solver
        m_alpha = m_inf / m_tau
        m_beta = (1.0 - m_inf) / m_tau
        h_alpha = h_inf / h_tau
        h_beta = (1.0 - h_inf) / h_tau
        
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha, m_beta)
        new_h = solve_gate_exponential(states["h"], delta_t, h_alpha, h_beta)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT: gK_Tst = gK_Tstbar * m^4 * h
        gK = params["gK_Tstbar"] * (states["m"]**4) * states["h"]
        return gK * (v - params["ek"])

    def init_state(self, v, params):
        """Standard INITIAL logic to set steady-state values."""
        v_shifted = v + 10.0
        m_inf = 1.0 / (1.0 + jnp.exp(-(v_shifted + 0.0) / 19.0))
        h_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 66.0) / 10.0))
        return {"m": m_inf, "h": h_inf}
