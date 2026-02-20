# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class Ca(Channel):
    """
    
    """

    def __init__(self, name="Ca"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gCabar_Ca": 1e-05
            }
        self.channel_states = {
            "m_Ca": 0.0,
            "h_Ca": 0.0
            }
        self._state_powers = {
            "m_Ca": {'power': 2},
            "h_Ca": {'power': 1}
            }
        self.ion = "ca"
        self.current_name = "i_ca"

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
        q10 = self.channel_params.get(f"q10_Ca")
        reference_temp = self.channel_params.get(f"temp_Ca")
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
        
        conditions = [v == -27, ~(v == -27)]
        choices = [v + 0.0001, v]
        v = np.select(conditions, choices)
        mAlpha = (0.055 * (-27 - v)) / (np.exp(((-27 - v) / 3.8)) - 1)
        mBeta = 0.94 * np.exp(((-75 - v) / 17))
        mInf = mAlpha / (mAlpha + mBeta)
        mTau = 1 / (mAlpha + mBeta)
        hAlpha = 0.000457 * np.exp(((-13 - v) / 50))
        hBeta = 0.0065 / (np.exp(((-v - 15) / 28)) + 1)
        hInf = hAlpha / (hAlpha + hBeta)
        hTau = 1 / (hAlpha + hBeta)
        return mInf, mTau, hInf, hTau

    def update_states(self, states, dt, v, params):
        m = states['m_Ca']
        h = states['h_Ca']
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        new_h = exponential_euler(h, dt, hInf, hTau)
        return {
            "m_Ca": new_m,
            "h_Ca": new_h
            }

    def compute_current(self, states, v, params):
        m = states['m_Ca']
        h = states['h_Ca']
        gbar = params["gbar_Ca"]
        E = params.get("E_ca", 140)
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**2 * h**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        return {
            "m_Ca": mInf,
            "h_Ca": hInf
            }

