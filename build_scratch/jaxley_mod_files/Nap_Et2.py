import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class Nap_Et2(Channel):
    def __init__(self, name=None):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gNap_Et2bar": 0.00001,  # S/cm2
            "ena": 50.0              # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ina"

    def update_states(self, states, delta_t, v, params):
        # Q10 Temperature scaling: qt = 2.3^((34-21)/10)
        qt = 2.3**(13.0 / 10.0)
        
        # Singularity protection for m rates at v = -38
        v_m = jnp.where(v == -38.0, v + 0.0001, v)
        
        # m gating logic
        m_inf = 1.0 / (1.0 + jnp.exp((v - -52.6) / -4.6))
        m_alpha = (0.182 * (v_m + 38.0)) / (1.0 - jnp.exp(-(v_m + 38.0) / 6.0))
        m_beta  = (0.124 * (-v_m - 38.0)) / (1.0 - jnp.exp(-(-v_m - 38.0) / 6.0))
        # mTau is 6 times faster (scaled by 1/6) than the alpha/beta sum
        m_tau = 6.0 * (1.0 / (m_alpha + m_beta)) / qt
        
        # Singularity protection for h rates at v = -17 and v = -64.4
        v_h1 = jnp.where(v == -17.0, v + 0.0001, v)
        v_h2 = jnp.where(v == -64.4, v + 0.0001, v)
        
        # h gating logic
        h_inf = 1.0 / (1.0 + jnp.exp((v - -48.8) / 10.0))
        h_alpha = -2.88e-6 * (v_h1 + 17.0) / (1.0 - jnp.exp((v_h1 + 17.0) / 4.63))
        h_beta = 6.94e-6 * (v_h2 + 64.4) / (1.0 - jnp.exp(-(v_h2 + 64.4) / 2.63))
        h_tau = (1.0 / (h_alpha + h_beta)) / qt
        
        # Convert to Alpha/Beta for solver
        m_a = m_inf / m_tau
        m_b = (1.0 - m_inf) / m_tau
        h_a = h_inf / h_tau
        h_b = (1.0 - h_inf) / h_tau
        
        new_m = solve_gate_exponential(states["m"], delta_t, m_a, m_b)
        new_h = solve_gate_exponential(states["h"], delta_t, h_a, h_b)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT: gNap_Et2 = gNap_Et2bar * m^3 * h
        gNa = params["gNap_Et2bar"] * (states["m"]**3) * states["h"]
        return gNa * (v - params["ena"])

    def init_state(self, v, params):
        m_inf = 1.0 / (1.0 + jnp.exp((v - -52.6) / -4.6))
        h_inf = 1.0 / (1.0 + jnp.exp((v - -48.8) / 10.0))
        return {"m": m_inf, "h": h_inf}
