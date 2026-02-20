import jax.numpy as jnp
from jaxley.synapses import IonotropicSynapse

class ProbGABAAB_EMS(IonotropicSynapse):
    def __init__(self):
        super().__init__()
        self.synapse_params = {
            "tau_r_GABAA": 0.2,
            "tau_d_GABAA": 8.0,
            "tau_r_GABAB": 3.5,
            "tau_d_GABAB": 260.9,
            "Use": 1.0,         # Initial release probability
            "Dep": 100.0,       # Depression (ms)
            "Fac": 10.0,        # Facilitation (ms)
            "e_GABAA": -80.0,   # Reversal potential GABAA
            "e_GABAB": -97.0,   # Reversal potential GABAB
            "gmax": 0.001,      # uS
            "GABAB_ratio": 0.0, # Typically 0 for purely fast inhibition
            "u0": 0.0
        }
        
        self.synapse_states = {
            "A_GABAA": 0.0,
            "B_GABAA": 0.0,
            "A_GABAB": 0.0,
            "B_GABAB": 0.0,
            "tsyn_fac": 0.0     # Last spike time
        }

    def init_state(self, v, params, **kwargs):
        """Fallback initialization to prevent 'NoneType' error."""
        return self.synapse_states

    def update_states(self, states, delta_t, v_post, params, spike_triggered):
        # 1. Exponential decay of states
        A_GABAA = states["A_GABAA"] * jnp.exp(-delta_t / params["tau_r_GABAA"])
        B_GABAA = states["B_GABAA"] * jnp.exp(-delta_t / params["tau_d_GABAA"])
        A_GABAB = states["A_GABAB"] * jnp.exp(-delta_t / params["tau_r_GABAB"])
        B_GABAB = states["B_GABAB"] * jnp.exp(-delta_t / params["tau_d_GABAB"])
        
        # 2. Peak factors for normalization
        tp_A = (params["tau_r_GABAA"] * params["tau_d_GABAA"]) / (params["tau_d_GABAA"] - params["tau_r_GABAA"]) * jnp.log(params["tau_d_GABAA"] / params["tau_r_GABAA"])
        factor_A = 1.0 / (-jnp.exp(-tp_A / params["tau_r_GABAA"]) + jnp.exp(-tp_A / params["tau_d_GABAA"]))
        
        tp_B = (params["tau_r_GABAB"] * params["tau_d_GABAB"]) / (params["tau_d_GABAB"] - params["tau_r_GABAB"]) * jnp.log(params["tau_d_GABAB"] / params["tau_r_GABAB"])
        factor_B = 1.0 / (-jnp.exp(-tp_B / params["tau_r_GABAB"]) + jnp.exp(-tp_B / params["tau_d_GABAB"]))

        # 3. Update states on spike
        # Here we use the deterministic ensemble average (weight * factor)
        # To make it probabilistic, you would multiply by a Bernoulli(Rstate * u)
        weight = 1.0 
        
        A_GABAA = jnp.where(spike_triggered, A_GABAA + weight * factor_A, A_GABAA)
        B_GABAA = jnp.where(spike_triggered, B_GABAA + weight * factor_A, B_GABAA)
        A_GABAB = jnp.where(spike_triggered, A_GABAB + weight * factor_B * params["GABAB_ratio"], A_GABAB)
        B_GABAB = jnp.where(spike_triggered, B_GABAB + weight * factor_B * params["GABAB_ratio"], B_GABAB)

        return {
            "A_GABAA": A_GABAA, "B_GABAA": B_GABAA, 
            "A_GABAB": A_GABAB, "B_GABAB": B_GABAB,
            "tsyn_fac": states["tsyn_fac"]
        }

    def compute_current(self, states, v_post, params):
        g_GABAA = params["gmax"] * (states["B_GABAA"] - states["A_GABAA"])
        g_GABAB = params["gmax"] * (states["B_GABAB"] - states["A_GABAB"])
        
        i_GABAA = g_GABAA * (v_post - params["e_GABAA"])
        i_GABAB = g_GABAB * (v_post - params["e_GABAB"])
        
        return i_GABAA + i_GABAB
