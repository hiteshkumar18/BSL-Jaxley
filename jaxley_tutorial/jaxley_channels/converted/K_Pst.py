# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class K_Pst(Channel):
    """
    
    """

    def __init__(self, name="K_Pst"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gbar_K_Pst": 1e-05
            }
        self.channel_states = {
            "m_K_Pst": 0.0,
            "h_K_Pst": 0.0
            }
        self._state_powers = {
            "m_K_Pst": {'power': 2},
            "h_K_Pst": {'power': 1}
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
        q10 = self.channel_params.get(f"q10_K_Pst")
        reference_temp = self.channel_params.get(f"temp_K_Pst")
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
        v = v + 10
        mInf = 1 / (1 + np.exp((-(v + 1) / 12)))
        conditions = [v < -50, ~(v < -50)]
        choices = [(1.25 + (175.03 * np.exp((-v * -0.026)))) / qt, (1.25 + (13 * np.exp((-v * 0.026)))) / qt]
        mTau = np.select(conditions, choices)
        hInf = 1 / (1 + np.exp((-(v + 54) / -11)))
        hTau = (360 + ((1010 + (24 * (v + 55))) * np.exp((-((v + 75) / 48) ** 2)))) / qt
        v = v - 10
        return mInf, mTau, hInf, hTau

    def update_states(self, states, dt, v, params):
        m = states['m_K_Pst']
        h = states['h_K_Pst']
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        new_h = exponential_euler(h, dt, hInf, hTau)
        return {
            "m_K_Pst": new_m,
            "h_K_Pst": new_h
            }

    def compute_current(self, states, v, params):
        m = states['m_K_Pst']
        h = states['h_K_Pst']
        gbar = params["gbar_K_Pst"]
        E = params.get("E_k", -80)
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**2 * h**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        return {
            "m_K_Pst": mInf,
            "h_K_Pst": hInf
            }

