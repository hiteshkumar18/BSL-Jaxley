# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class Im(Channel):
    """
    
    """

    def __init__(self, name="Im"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gImbar_Im": 1e-05
            }
        self.channel_states = {
            "m_Im": 0.0
            }
        self._state_powers = {
            "m_Im": {'power': 1}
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
        q10 = self.channel_params.get(f"q10_Im")
        reference_temp = self.channel_params.get(f"temp_Im")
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
        
        qt = 2.3 ** ((34 - 21) / 10)
        mAlpha = 0.0033 * np.exp(((2.5 * 0.04) * (v - -35)))
        mBeta = 0.0033 * np.exp(((-2.5 * 0.04) * (v - -35)))
        mInf = mAlpha / (mAlpha + mBeta)
        mTau = (1 / (mAlpha + mBeta)) / qt
        return mInf, mTau

    def update_states(self, states, dt, v, params):
        m = states['m_Im']
        mInf, mTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        return {
            "m_Im": new_m
            }

    def compute_current(self, states, v, params):
        m = states['m_Im']
        gbar = params["gbar_Im"]
        E = params.get("E_k", -80)
        mInf, mTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau = self.compute_kinetic_variables(v)
        return {
            "m_Im": mInf
            }

