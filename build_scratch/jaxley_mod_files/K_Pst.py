import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class K_Pst(Channel):
    def __init__(self, name=None):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gK_Pstbar": 0.00001,  # S/cm2
            "ek": -85.0           # mV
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
        m_inf = 1.0 / (1.0 + jnp.exp(-(v_shifted + 1.0) / 12.0))
        
        # Conditional mTau logic using jnp.where for JIT compatibility
        # if v < -50: mTau = (1.25 + 175.03 * exp(v * 0.026)) / qt
        # else: mTau = (1.25 + 13 * exp(-v * 0.026)) / qt
        m_tau = jnp.where(
            v_shifted < -50.0,
            (1.25 + 175.03 * jnp.exp(v_shifted * 0.026)),
            (1.25 + 13.0 * jnp.exp(-v_shifted * 0.026))
        ) / qt
        
        # h gating logic
        h_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 54.0) / 11.0))
        h_tau = (360.0 + (1010.0 + 24.0 * (v_shifted + 55.0)) * jnp.exp(-((v_shifted + 75.0) / 48.0)**2)) / qt
        
        # Convert Inf/Tau to Alpha/Beta for solver
        m_alpha = m_inf / m_tau
        m_beta = (1.0 - m_inf) / m_tau
        h_alpha = h_inf / h_tau
        h_beta = (1.0 - h_inf) / h_tau
        
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha, m_beta)
        new_h = solve_gate_exponential(states["h"], delta_t, h_alpha, h_beta)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT: gK_Pst = gK_Pstbar * m^2 * h
        gK = params["gK_Pstbar"] * (states["m"]**2) * states["h"]
        return gK * (v - params["ek"])

    def init_state(self, v, params):
        v_shifted = v + 10.0
        m_inf = 1.0 / (1.0 + jnp.exp(-(v_shifted + 1.0) / 12.0))
        h_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 54.0) / 11.0))
        return {"m": m_inf, "h": h_inf}
