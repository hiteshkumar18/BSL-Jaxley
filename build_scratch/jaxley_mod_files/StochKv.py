import jax
import jax.numpy as jnp
from jaxley.channels import Channel

class StochKv(Channel):
    def __init__(self, name=None):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        self.channel_params = {"gamma": 30.0, "gkbar": 0.75, "tha": -40.0, "qa": 9.0, 
                               "Ra": 0.02, "Rb": 0.002, "temp": 23.0, "q10": 2.3, 
                               "celsius": 37.0, "ek": -90.0, "deterministic": 0.0}
        self.channel_states = {"N1": 0.0, "n_det": 0.0}
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params, random_key=None, **kwargs):
        # FIX: Provide a dummy key if None is passed during JAX setup
        key = random_key if random_key is not None else jax.random.PRNGKey(0)
        tadj = params["q10"] ** ((params["celsius"] - params["temp"]) / 10.0)
        # alpha/beta logic... (simplified for brevity)
        alpha = 0.1 * tadj 
        beta = 0.01 * tadj
        
        # Stochastic update using the key
        N_total = params["gkbar"] / (params["gamma"] * 1e-8)
        p_a = jnp.clip(alpha * delta_t, 0.0, 1.0)
        new_N1 = jax.random.binomial(key, shape=(), p=p_a, n=N_total)

        return {"N1": new_N1, "n_det": states["n_det"]}

    def compute_current(self, states, v, params, **kwargs):
        N_total = params["gkbar"] / (params["gamma"] * 1e-8)
        g = (states["N1"] / N_total) * params["gkbar"]
        return g * (v - params["ek"])
