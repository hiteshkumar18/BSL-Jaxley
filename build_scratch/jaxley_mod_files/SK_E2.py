import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class SK_E2(Channel):
    def __init__(self, name=None):
        # 1. MANDATORY: This must be the FIRST line
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gSK_E2bar": 0.000001, # S/cm2
            "zTau": 1.0,           # ms
            "ek": -85.0            # mV
        }
        
        # STATE block
        self.channel_states = {
            "z": 0.0
        }
        
        # Look for 'cai' from the ion accumulation model
        self.use_ion_concentrations = {"ca": "internal"}
        self.current_name = "ik"

    def update_states(self, states, delta_t, v, params, ion_concentrations=None, **kwargs):
        # Safety fallback if ion_concentrations is missing during internal vmap
        cai = ion_concentrations["ca"] if (ion_concentrations is not None and "ca" in ion_concentrations) else 5e-5
        
        # Singularity protection for ca < 1e-7
        ca_safe = jnp.where(cai < 1e-07, cai + 1e-07, cai)
        
        # zInf calculation
        z_inf = 1.0 / (1.0 + jnp.power(0.00043 / ca_safe, 4.8))
        
        # z' = (z_inf - z) / z_tau
        z_alpha = z_inf / params["zTau"]
        z_beta = (1.0 - z_inf) / params["zTau"]
        
        new_z = solve_gate_exponential(states["z"], delta_t, z_alpha, z_beta)
        return {"z": new_z}

    def compute_current(self, states, v, params, ion_concentrations=None, **kwargs):
        gSK = params["gSK_E2bar"] * states["z"]
        return gSK * (v - params["ek"])

    def init_state(self, v, params, ion_concentrations=None, **kwargs):
        cai = ion_concentrations["ca"] if (ion_concentrations is not None and "ca" in ion_concentrations) else 5e-5
        ca_safe = jnp.where(cai < 1e-07, cai + 1e-07, cai)
        z_inf = 1.0 / (1.0 + jnp.power(0.00043 / ca_safe, 4.8))
        return {"z": z_inf}
