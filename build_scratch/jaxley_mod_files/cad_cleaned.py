import jax.numpy as jnp
from jaxley.channels import Channel

class cad_cleaned(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "depth": 0.1,        # microns (shell depth)
            "taur": 200.0,       # ms (decay time constant)
            "cainf": 100e-6,     # mM (resting concentration)
        }
        
        # STATE block
        self.channel_states = {
            "ca": 100e-6         # Initialized to cainf
        }
        
        # Tell Jaxley this class manages 'ca' concentrations
        self.write_ion_concentrations = {"ca": "internal"}
        # It READS the calcium current (ica) to update concentration
        self.use_ion_currents = {"ca": "ica"}

    def update_states(self, states, delta_t, v, params, ion_currents=None, **kwargs):
        # Physical Constant: FARADAY (Coulombs/mole)
        FARADAY = 96485.332
        
        # Access the inward calcium current (ica)
        # Note: ica is usually negative for inward flow; 
        # drive_channel becomes positive to increase concentration.
        ica = ion_currents["ca"] if (ion_currents is not None and "ca" in ion_currents) else 0.0
        
        # drive_channel = - (10000) * ica / (2 * FARADAY * depth)
        drive_channel = -(10000.0 * ica) / (2.0 * FARADAY * params["depth"])
        
        # NEURON: if (drive_channel <= 0.) { drive_channel = 0. }
        # Ensures only inward current (negative ica) increases concentration
        drive_safe = jnp.where(drive_channel <= 0.0, 0.0, drive_channel)
        
        # ODE: ca' = drive_channel + (cainf - ca) / taur
        ca = states["ca"]
        dca_dt = drive_safe + (params["cainf"] - ca) / params["taur"]
        
        # Forward Euler Update
        new_ca = ca + delta_t * dca_dt
        
        # Floor to prevent negative concentrations
        new_ca = jnp.where(new_ca < 0.0, params["cainf"], new_ca)
        
        return {"ca": new_ca}

    def compute_current(self, states, v, params, **kwargs):
        # This mechanism is an ion manager; it does not produce its own current
        return 0.0

    def init_state(self, v, params, **kwargs):
        # INITIAL block: ca = cainf
        return {"ca": params["cainf"]}
