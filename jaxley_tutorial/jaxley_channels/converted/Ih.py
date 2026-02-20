# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class Ih(Channel):
    """
    
    """

    def __init__(self, name="Ih"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gbar_Ih": 1e-05,
            "ehcn_Ih": -45.0
            }
        self.channel_states = {
            "m_Ih": 0.0
            }
        self._state_powers = {
            "m_Ih": {'power': 1}
            }
        self.ion = "None"
        self.current_name = "i_None"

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
        q10 = self.channel_params.get(f"q10_Ih")
        reference_temp = self.channel_params.get(f"temp_Ih")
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
        
        conditions = [v == -154.9, ~(v == -154.9)]
        choices = [v + 0.0001, v]
        v = np.select(conditions, choices)
        mAlpha = ((0.001 * 6.43) * (v + 154.9)) / (np.exp(((v + 154.9) / 11.9)) - 1)
        mBeta = (0.001 * 193) * np.exp((v / 33.1))
        mInf = mAlpha / (mAlpha + mBeta)
        mTau = 1 / (mAlpha + mBeta)
        return mInf, mTau

    def update_states(self, states, dt, v, params):
        m = states['m_Ih']
        mInf, mTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        return {
            "m_Ih": new_m
            }

    def compute_current(self, states, v, params):
        m = states['m_Ih']
        gbar = params["gbar_Ih"]
        E = params.get("ehcn_Ih", None)
        mInf, mTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau = self.compute_kinetic_variables(v)
        return {
            "m_Ih": mInf
            }

