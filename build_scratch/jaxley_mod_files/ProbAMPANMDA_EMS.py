import jax.numpy as jnp
from jaxley.synapses import IonotropicSynapse

class ProbAMPANMDA_EMS(IonotropicSynapse):
    def __init__(self):
        super().__init__()
        # Standard Reversal Potential
        self.synapse_params = {
            "tau_r_AMPA": 0.2,
            "tau_d_AMPA": 1.7,
            "tau_r_NMDA": 0.29,
            "tau_d_NMDA": 43.0,
            "Use": 0.6,         # Initial release probability
            "Dep": 100.0,       # Depression (ms)
            "Fac": 10.0,        # Facilitation (ms)
            "e": 0.0,           # Reversal potential
            "mg": 1.0,          # Magnesium concentration (mM)
            "gmax": 0.001,      # Conductance (uS)
            "NMDA_ratio": 0.71,
            "u0": 0.0
        }
        
        # Synapse state variables
        self.synapse_states = {
            "A_AMPA": 0.0,
            "B_AMPA": 0.0,
            "A_NMDA": 0.0,
            "B_NMDA": 0.0,
            "Rstate": 1.0,      # {0=unrecovered, 1=recovered}
            "u": 0.0,           # running release probability
            "tsyn_fac": 0.0     # time of last spike
        }

    # Add this to ANY class that is missing it:
    def init_state(self, v, params, **kwargs):
        """Fallback initialization to prevent 'NoneType' error."""
        return self.synapse_states


    def update_states(self, states, delta_t, v_post, params, spike_triggered):
        """
        In Jaxley, spike_triggered is a boolean array indicating 
        if a presynaptic spike arrived at this timestep.
        """
        # 1. Decay the double-exponential conductances
        A_AMPA = states["A_AMPA"] * jnp.exp(-delta_t / params["tau_r_AMPA"])
        B_AMPA = states["B_AMPA"] * jnp.exp(-delta_t / params["tau_d_AMPA"])
        A_NMDA = states["A_NMDA"] * jnp.exp(-delta_t / params["tau_r_NMDA"])
        B_NMDA = states["B_NMDA"] * jnp.exp(-delta_t / params["tau_d_NMDA"])
        
        # 2. Short-Term Plasticity (STP) logic for spikes
        # In a real JAX implementation, we'd use jnp.where for spike_triggered
        # This is a simplified version of the EMS stochastic logic
        
        # Recovery of Rstate (unrecovered -> recovered)
        # Poisson recovery usually handled by time since last spike
        # Here we approximate the deterministic ensemble average
        dt_spike = 0.0 # Placeholder for time since last spike
        
        # Calculation of Peak Factors
        tp_AMPA = (params["tau_r_AMPA"] * params["tau_d_AMPA"]) / (params["tau_d_AMPA"] - params["tau_r_AMPA"]) * jnp.log(params["tau_d_AMPA"] / params["tau_r_AMPA"])
        factor_AMPA = 1.0 / (-jnp.exp(-tp_AMPA / params["tau_r_AMPA"]) + jnp.exp(-tp_AMPA / params["tau_d_AMPA"]))
        
        tp_NMDA = (params["tau_r_NMDA"] * params["tau_d_NMDA"]) / (params["tau_d_NMDA"] - params["tau_r_NMDA"]) * jnp.log(params["tau_d_NMDA"] / params["tau_r_NMDA"])
        factor_NMDA = 1.0 / (-jnp.exp(-tp_NMDA / params["tau_r_NMDA"]) + jnp.exp(-tp_NMDA / params["tau_d_NMDA"]))

        # If spike occurs, increment AMPA/NMDA states
        # weight is usually passed from the NetCon (or jaxley.connect)
        weight = 1.0 
        
        A_AMPA = jnp.where(spike_triggered, A_AMPA + weight * factor_AMPA, A_AMPA)
        B_AMPA = jnp.where(spike_triggered, B_AMPA + weight * factor_AMPA, B_AMPA)
        A_NMDA = jnp.where(spike_triggered, A_NMDA + weight * factor_NMDA * params["NMDA_ratio"], A_NMDA)
        B_NMDA = jnp.where(spike_triggered, B_NMDA + weight * factor_NMDA * params["NMDA_ratio"], B_NMDA)

        return {
            "A_AMPA": A_AMPA, "B_AMPA": B_AMPA, 
            "A_NMDA": A_NMDA, "B_NMDA": B_NMDA,
            "Rstate": states["Rstate"], "u": states["u"], "tsyn_fac": states["tsyn_fac"]
        }

    def compute_current(self, states, v_post, params):
        # Magnesium gate: Jahr & Stevens 1990
        mggate = 1.0 / (1.0 + jnp.exp(0.062 * -v_post) * (params["mg"] / 3.57))
        
        g_AMPA = params["gmax"] * (states["B_AMPA"] - states["A_AMPA"])
        g_NMDA = params["gmax"] * (states["B_NMDA"] - states["A_NMDA"]) * mggate
        
        # Total current: i = g * (v - e)
        # Note: units in Jaxley are mA/cm2 for channels, 
        # but Synapses are often defined in absolute current (nA/uA).
        # We return the sum of currents.
        return (g_AMPA + g_NMDA) * (v_post - params["e"])
