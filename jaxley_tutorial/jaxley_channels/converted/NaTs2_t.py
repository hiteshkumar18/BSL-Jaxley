# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class NaTs2_t(Channel):
    """
    
    """

    def __init__(self, name="NaTs2_t"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gNaTs2_tbar_NaTs2_t": 1e-05
            }
        self.channel_states = {
            "m_NaTs2_t": 0.0,
            "h_NaTs2_t": 0.0
            }
        self._state_powers = {
            "m_NaTs2_t": {'power': 3},
            "h_NaTs2_t": {'power': 1}
            }
        self.ion = "na"
        self.current_name = "i_na"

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
        q10 = self.channel_params.get(f"q10_NaTs2_t")
        reference_temp = self.channel_params.get(f"temp_NaTs2_t")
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
        conditions = [v == -32, ~(v == -32)]
        choices = [v + 0.0001, v]
        v = np.select(conditions, choices)
        mAlpha = (0.182 * (v - -32)) / (1 - np.exp((-(v - -32) / 6)))
        mBeta = (0.124 * (-v - 32)) / (1 - np.exp((-(-v - 32) / 6)))
        mInf = mAlpha / (mAlpha + mBeta)
        mTau = (1 / (mAlpha + mBeta)) / qt
        conditions = [v == -60, ~(v == -60)]
        choices = [v + 0.0001, v]
        v = np.select(conditions, choices)
        hAlpha = (-0.015 * (v - -60)) / (1 - np.exp(((v - -60) / 6)))
        hBeta = (-0.015 * (-v - 60)) / (1 - np.exp(((-v - 60) / 6)))
        hInf = hAlpha / (hAlpha + hBeta)
        hTau = (1 / (hAlpha + hBeta)) / qt
        return mInf, mTau, hInf, hTau

    def update_states(self, states, dt, v, params):
        m = states['m_NaTs2_t']
        h = states['h_NaTs2_t']
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        new_h = exponential_euler(h, dt, hInf, hTau)
        return {
            "m_NaTs2_t": new_m,
            "h_NaTs2_t": new_h
            }

    def compute_current(self, states, v, params):
        m = states['m_NaTs2_t']
        h = states['h_NaTs2_t']
        gbar = params["gbar_NaTs2_t"]
        E = params.get("E_na", 60)
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**3 * h**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        return {
            "m_NaTs2_t": mInf,
            "h_NaTs2_t": hInf
            }

