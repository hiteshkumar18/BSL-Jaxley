# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class SK_E2(Channel):
    """
    
    """

    def __init__(self, name="SK_E2"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gSK_E2bar_SK_E2": 1e-06,
            "zTau_SK_E2": 1
            }
        self.channel_states = {
            "z_SK_E2": 0.0
            }
        self._state_powers = {
            "z_SK_E2": {'power': 1}
            }
        self.ion = "k"
        self.current_name = "i_k"

        self.independent_var_name = "cai"
        self.tadj = 1

    def set_tadj(self, temperature):
        """
        Set the temperature adjustment factor for the channel kinetics.

        Parameters
        ----------
        temperature : float
            The temperature in degrees Celsius.

        Notes
        -----
        The temperature adjustment factor is calculated as:
        tadj = q10 ** ((temperature - reference_temp) / 10)
        where q10 is the temperature coefficient and reference_temp is the
        temperature at which the channel kinetics were measured.
        """
        q10 = self.channel_params.get(f"q10_SK_E2")
        reference_temp = self.channel_params.get(f"temp_SK_E2")
        if q10 is None or reference_temp is None:
            self.tadj = 1
            print(f"Warning: q10 or reference temperature not set for {self.name}. Using default tadj = 1.")
        else:
            self.tadj = q10 ** ((temperature - reference_temp) / 10)

    def __getitem__(self, item):
        return self.channel_params[item]

    def __setitem__(self, item, value):
        self.channel_params[item] = value
        
    
    def compute_kinetic_variables(self, ca):
        zTau = self.channel_params.get("zTau_SK_E2", 1)
        
        conditions = [ca < 1e-07, ~(ca < 1e-07)]
        choices = [ca + 1e-07, ca]
        ca = np.select(conditions, choices)
        zInf = 1 / (1 + ((0.00043 / ca) ** 4.8))
        return zInf, zTau

    def update_states(self, states, dt, v, params):
        z = states['z_SK_E2']
        cai = states["CaCon_i"]
        zInf, zTau = self.compute_kinetic_variables(ca)
        new_z = exponential_euler(z, dt, zInf, zTau)
        return {
            "z_SK_E2": new_z
            }

    def compute_current(self, states, v, params):
        z = states['z_SK_E2']
        gbar = params["gbar_SK_E2"]
        cai = states["CaCon_i"]
        E = params.get("E_k", -80)
        zInf, zTau = self.compute_kinetic_variables(ca)
        g = self.tadj * gbar * z**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        cai = states["CaCon_i"]
        zInf, zTau = self.compute_kinetic_variables(ca)
        return {
            "z_SK_E2": zInf
            }

