import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class kca(Channel):
    def __init__(self, name=None):
        # Mandatory for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        # gbar: 10 pS/um2 = 0.001 S/cm2
        self.channel_params = {
            "gbar": 0.001,      
            "Ra": 0.01,         # /ms
            "Rb": 0.02,         # /ms
            "caix": 1.0,
            "ek": -90.0,        # mV
            "temp": 23.0,       # degC
            "q10": 2.3,
            "celsius": 37.0     # degC
        }
        
        # STATE block
        self.channel_states = {
            "n": 0.0
        }
        
        # Dependencies: Reads internal calcium
        self.use_ion_concentrations = {"ca": "internal"}
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params, ion_concentrations=None, **kwargs):
        # Access internal calcium (fallback to 100nM if missing)
        cai = ion_concentrations["ca"] if (ion_concentrations is not None and "ca" in ion_concentrations) else 1e-4
        
        # Temperature adjustment: tadj = q10^((celsius - temp)/10)
        tadj = params["q10"]**((params["celsius"] - params["temp"]) / 10.0)
        
        # rates(cai) logic
        # a = Ra * cai^caix
        # b = Rb
        a = params["Ra"] * jnp.power(cai, params["caix"])
        b = params["Rb"]
        
        # ntau = 1/tadj/(a+b) -> which means alpha and beta are scaled by tadj
        # ninf = a/(a+b)
        alpha = a * tadj
        beta = b * tadj
        
        # solve n' = (ninf - n) / ntau
        new_n = solve_gate_exponential(states["n"], delta_t, alpha, beta)
        
        return {"n": new_n}

    def compute_current(self, states, v, params, ion_concentrations=None, **kwargs):
        # Temperature adjustment
        tadj = params["q10"]**((params["celsius"] - params["temp"]) / 10.0)
        
        # gk = tadj * gbar * n
        # ik = gk * (v - ek)
        gk = tadj * params["gbar"] * states["n"]
        return gk * (v - params["ek"])

    def init_state(self, v, params, ion_concentrations=None, **kwargs):
        cai = ion_concentrations["ca"] if (ion_concentrations is not None and "ca" in ion_concentrations) else 1e-4
        a = params["Ra"] * jnp.power(cai, params["caix"])
        b = params["Rb"]
        return {"n": a / (a + b)}
