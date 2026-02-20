import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class na(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        # gbar: 1000 pS/um2 = 0.1 S/cm2
        self.channel_params = {
            "gbar": 0.1,         
            "vshift": -10.0,     # mV
            "tha": -35.0,        # v 1/2 for act
            "qa": 9.0,           # act slope
            "Ra": 0.182,         # /ms
            "Rb": 0.124,         # /ms
            "thi1": -50.0,       # v 1/2 for inact
            "thi2": -75.0,       # v 1/2 for inact
            "qi": 5.0,           # inact tau slope
            "thinf": -65.0,      # inact inf slope
            "qinf": 6.2,         # inact inf slope
            "Rg": 0.0091,        # /ms
            "Rd": 0.024,         # /ms
            "temp": 23.0,        # degC
            "q10": 2.3,
            "celsius": 37.0,     # degC
            "ena": 50.0          # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ina"

    def efun(self, z):
        """JAX-compatible efun to handle singularities at z=0."""
        return jnp.where(jnp.abs(z) < 1e-6, 1.0 - z/2.0, z / (jnp.exp(z) - 1.0))

    def update_states(self, states, delta_t, v, params):
        # Apply global voltage shift
        vm = v + params["vshift"]
        
        # Temperature adjustment
        tadj = params["q10"]**((params["celsius"] - params["temp"]) / 10.0)
        
        # Activation "m"
        a_m = params["Ra"] * params["qa"] * self.efun((params["tha"] - vm) / params["qa"])
        b_m = params["Rb"] * params["qa"] * self.efun((vm - params["tha"]) / params["qa"])
        
        # Inactivation "h"
        a_h = params["Rd"] * params["qi"] * self.efun((params["thi1"] - vm) / params["qi"])
        b_h = params["Rg"] * params["qi"] * self.efun((vm - params["thi2"]) / params["qi"])
        
        # HH-style inf/tau conversion using tadj
        # m' = (minf - m) / (mtau) where mtau = 1/tadj/(a+b)
        alpha_m = a_m * tadj
        beta_m  = b_m * tadj
        
        # hinf = 1 / (1 + exp((vm - thinf) / qinf))
        # h' = (hinf - h) / (htau) where htau = 1/tadj/(a+b)
        h_inf = 1.0 / (1.0 + jnp.exp((vm - params["thinf"]) / params["qinf"]))
        h_tau = 1.0 / (tadj * (a_h + b_h))
        
        # Convert h to alpha/beta for solver
        alpha_h = h_inf / h_tau
        beta_h  = (1.0 - h_inf) / h_tau
        
        new_m = solve_gate_exponential(states["m"], delta_t, alpha_m, beta_m)
        new_h = solve_gate_exponential(states["h"], delta_t, alpha_h, beta_h)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        tadj = params["q10"]**((params["celsius"] - params["temp"]) / 10.0)
        # gna = tadj * gbar * m^3 * h
        gna = tadj * params["gbar"] * (states["m"]**3) * states["h"]
        return gna * (v - params["ena"])

    def init_state(self, v, params):
        vm = v + params["vshift"]
        a_m = params["Ra"] * params["qa"] * self.efun((params["tha"] - vm) / params["qa"])
        b_m = params["Rb"] * params["qa"] * self.efun((vm - params["tha"]) / params["qa"])
        m_inf = a_m / (a_m + b_m)
        h_inf = 1.0 / (1.0 + jnp.exp((vm - params["thinf"]) / params["qinf"]))
        return {"m": m_inf, "h": h_inf}
