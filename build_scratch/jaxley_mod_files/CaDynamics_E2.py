import jax.numpy as jnp
from jaxley.channels import Channel

class CaDynamics_E2(Channel):
    def __init__(self, name=None):
        # Mandatory flag for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gamma": 0.05,       # percent of free calcium
            "decay": 80.0,       # ms
            "depth": 0.1,        # microns
            "minCai": 1e-4       # mM (100 nM)
        }
        
        # STATE block
        self.channel_states = {
            "ca": 1e-4           # Starting cai (mM)
        }
        
        # This tells Jaxley this mechanism MANAGES 'ca' concentrations
        self.write_ion_concentrations = {"ca": "internal"}
        # It READS the calcium current to update 'ca'
        self.use_ion_currents = {"ca": "ica"}

    def update_states(self, states, delta_t, v, params, ion_currents=None, **kwargs):
        # Physical Constant
        FARADAY = 96485.332  # Coulombs
        
        # Access the total calcium current (ica)
        # Note: ica is usually negative for inward flow
        ica = ion_currents["ca"] if (ion_currents is not None and "ca" in ion_currents) else 0.0
        
        # Current state
        cai = states["ca"]
        
        # ODE: cai' = -(10000)*(ica*gamma/(2*FARADAY*depth)) - (cai - minCai)/decay
        # drive = calcium entry scaled by FARADAY and depth
        drive = -(10000.0) * (ica * params["gamma"] / (2.0 * FARADAY * params["depth"]))
        
        # removal = homeostatic decay back to minCai
        removal = (cai - params["minCai"]) / params["decay"]
        
        # Forward Euler Update
        new_ca = cai + delta_t * (drive - removal)
        
        # Physical floor to ensure concentration never becomes negative
        new_ca = jnp.where(new_ca < params["minCai"], params["minCai"], new_ca)
        
        return {"ca": new_ca}

    def compute_current(self, states, v, params, **kwargs):
        # This mechanism is a buffer/pump; it does not produce a membrane current
        return 0.0

    def init_state(self, v, params, **kwargs):
        # INITIAL block: cai = minCai
        return {"ca": params["minCai"]}
