import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class km(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        # gbar: 10 pS/um2 = 0.001 S/cm2
        self.channel_params = {
            "gbar": 0.001,      
            "tha": -30.0,       # v 1/2 for inf
            "qa": 9.0,          # inf slope
            "Ra": 0.001,        # max act rate (/ms)
            "Rb": 0.001,        # max deact rate (/ms)
            "temp": 23.0,       # original temp
            "q10": 2.3,
            "celsius": 37.0,    # operating temp
            "ek": -90.0         # mV
        }
        
        # STATE block
        self.channel_states = {
            "n": 0.0
        }
        
        self.current_name = "ik"

    def efun(self, z):
        """JAX-compatible efun to handle singularities at z=0."""
        return jnp.where(jnp.abs(z) < 1e-4, 1.0 - z/2.0, z / (jnp.exp(z) - 1.0))

    def update_states(self, states, delta_t, v, params):
        # Temperature adjustment
        tadj = params["q10"]**((params["celsius"] - params["temp"]) / 10.0)
        
        # Rates logic from PROCEDURE rates
        # a = Ra * qa * efun(-(v - tha)/qa)
        # b = Rb * qa * efun((v - tha)/qa)
        a = params["Ra"] * params["qa"] * self.efun(-(v - params["tha"]) / params["qa"])
        b = params["Rb"] * params["qa"] * self.efun((v - params["tha"]) / params["qa"])
        
        # Convert to Alpha/Beta for solver
        # ntau = 1/tadj/(a+b), ninf = a/(a+b)
        # alpha = ninf/ntau = a*tadj, beta = (1-ninf)/ntau = b*tadj
        alpha = a * tadj
        beta  = b * tadj
        
        new_n = solve_gate_exponential(states["n"], delta_t, alpha, beta)
        
        return {"n": new_n}

    def compute_current(self, states, v, params):
        tadj = params["q10"]**((params["celsius"] - params["temp"]) / 10.0)
        # gk = tadj * gbar * n
        gk = tadj * params["gbar"] * states["n"]
        return gk * (v - params["ek"])

    def init_state(self, v, params):
        a = params["Ra"] * params["qa"] * self.efun(-(v - params["tha"]) / params["qa"])
        b = params["Rb"] * params["qa"] * self.efun((v - params["tha"]) / params["qa"])
        return {"n": a / (a + b)}
