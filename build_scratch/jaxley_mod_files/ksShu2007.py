import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class KdShu2007(Channel):
    def __init__(self, name=None):
        # Mandatory for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gkbar": 0.1,        # S/cm2 (mho/cm2)
            "ek": -100.0,        # mV
            "vhalfm": -43.0,     # mV
            "km": 8.0,
            "vhalfh": -67.0,     # mV
            "kh": 7.3,
            "q10": 2.3,
            "celsius": 37.0      # Standard operating temp
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params):
        # Q10 Temperature scaling: qt = q10^((celsius-22)/10)
        qt = params["q10"]**((params["celsius"] - 22.0) / 10.0)
        
        # m gating logic: minf = 1 - 1 / (1 + exp((v - vhalfm) / km))
        m_inf = 1.0 - 1.0 / (1.0 + jnp.exp((v - params["vhalfm"]) / params["km"]))
        # h gating logic: hinf = 1 / (1 + exp((v - vhalfh) / kh))
        h_inf = 1.0 / (1.0 + jnp.exp((v - params["vhalfh"]) / params["kh"]))
        
        # Taus from .mod file (scaled by qt)
        m_tau = 0.6 / qt
        h_tau = 1500.0 / qt
        
        # Convert to Alpha/Beta for Jaxley's exponential Euler
        m_alpha, m_beta = m_inf / m_tau, (1.0 - m_inf) / m_tau
        h_alpha, h_beta = h_inf / h_tau, (1.0 - h_inf) / h_tau
        
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha, m_beta)
        new_h = solve_gate_exponential(states["h"], delta_t, h_alpha, h_beta)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT: ik = gkbar * m * h * (v - ek)
        gk = params["gkbar"] * states["m"] * states["h"]
        return gk * (v - params["ek"])

    def init_state(self, v, params):
        m_inf = 1.0 - 1.0 / (1.0 + jnp.exp((v - params["vhalfm"]) / params["km"]))
        h_inf = 1.0 / (1.0 + jnp.exp((v - params["vhalfh"]) / params["kh"]))
        return {"m": m_inf, "h": h_inf}
