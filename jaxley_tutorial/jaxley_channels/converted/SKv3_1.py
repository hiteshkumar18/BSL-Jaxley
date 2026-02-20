# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class SKv3_1(Channel):
    """
    
    """

    def __init__(self, name="SKv3_1"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gbar_SKv3_1": 1e-05
            }
        self.channel_states = {
            "m_SKv3_1": 0.0
            }
        self._state_powers = {
            "m_SKv3_1": {'power': 1}
            }
        self.ion = "k"
        self.current_name = "i_k"

        self.independent_var_name = "v"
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
        q10 = self.channel_params.get(f"q10_SKv3_1")
        reference_temp = self.channel_params.get(f"temp_SKv3_1")
        if q10 is None or reference_temp is None:
            self.tadj = 1
            print(f"Warning: q10 or reference temperature not set for {self.name}. Using default tadj = 1.")
        else:
            self.tadj = q10 ** ((temperature - reference_temp) / 10)

    def __getitem__(self, item):
        return self.channel_params[item]

    def __setitem__(self, item, value):
        self.channel_params[item] = value
        
    
    def compute_kinetic_variables(self, v):
        
        mInf = 1 / (1 + np.exp(((v - 18.7) / -9.7)))
        mTau = (0.2 * 20.0) / (1 + np.exp(((v - -46.56) / -44.14)))
        return mInf, mTau

    def update_states(self, states, dt, v, params):
        m = states['m_SKv3_1']
        mInf, mTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        return {
            "m_SKv3_1": new_m
            }

    def compute_current(self, states, v, params):
        m = states['m_SKv3_1']
        gbar = params["gbar_SKv3_1"]
        E = params.get("E_k", -80)
        mInf, mTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau = self.compute_kinetic_variables(v)
        return {
            "m_SKv3_1": mInf
            }

