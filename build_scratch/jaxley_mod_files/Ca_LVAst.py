import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class Ca_LVAst(Channel):
    def __init__(self, name=None):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gCa_LVAstbar": 0.00001,  # S/cm2
            "eca": 120.0             # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ica"

    def update_states(self, states, delta_t, v, params):
        # Temperature scaling: qt = 2.3^((34-21)/10)
        qt = 2.3**(13.0 / 10.0)
        
        # Junction potential shift: v = v + 10
        v_shifted = v + 10.0
        
        # m gating logic
        m_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 30.0) / -6.0))
        m_tau = (5.0 + 20.0 / (1.0 + jnp.exp((v_shifted + 25.0) / 5.0))) / qt
        
        # h gating logic
        h_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 80.0) / 6.4))
        h_tau = (20.0 + 50.0 / (1.0 + jnp.exp((v_shifted + 40.0) / 7.0))) / qt
        
        # Convert Inf/Tau to Alpha/Beta for Jaxley solver
        # m' = (m_inf - m) / m_tau  =>  alpha = m_inf/m_tau, beta = (1-m_inf)/m_tau
        m_alpha = m_inf / m_tau
        m_beta = (1.0 - m_inf) / m_tau
        
        h_alpha = h_inf / h_tau
        h_beta = (1.0 - h_inf) / h_tau
        
        new_m = solve_gate_exponential(states["m"], delta_t, m_alpha, m_beta)
        new_h = solve_gate_exponential(states["h"], delta_t, h_alpha, h_beta)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT: gCa = gCa_LVAstbar * m^2 * h
        gCa = params["gCa_LVAstbar"] * (states["m"]**2) * states["h"]
        return gCa * (v - params["eca"])

    def init_state(self, v, params):
        v_shifted = v + 10.0
        m_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 30.0) / -6.0))
        h_inf = 1.0 / (1.0 + jnp.exp((v_shifted + 80.0) / 6.4))
        return {"m": m_inf, "h": h_inf}
