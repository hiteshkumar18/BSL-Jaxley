# This Python channel class was automatically generated from a MOD file
# using DendroTweaks toolbox, dendrotweaks.dendrites.gr


from jaxley.channels import Channel
from jaxley.solver_gate import exponential_euler
import jax.numpy as np

class Ca_LVAst(Channel):
    """
    
    """

    def __init__(self, name="Ca_LVAst"):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name=name)
        self.channel_params = {
            "gCa_LVAstbar_Ca_LVAst": 1e-05
            }
        self.channel_states = {
            "m_Ca_LVAst": 0.0,
            "h_Ca_LVAst": 0.0
            }
        self._state_powers = {
            "m_Ca_LVAst": {'power': 2},
            "h_Ca_LVAst": {'power': 1}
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
        q10 = self.channel_params.get(f"q10_Ca_LVAst")
        reference_temp = self.channel_params.get(f"temp_Ca_LVAst")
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
        mInf = 1.0 / (1 + np.exp(((v - -30.0) / -6)))
        mTau = (5.0 + (20.0 / (1 + np.exp(((v - -25.0) / 5))))) / qt
        hInf = 1.0 / (1 + np.exp(((v - -80.0) / 6.4)))
        hTau = (20.0 + (50.0 / (1 + np.exp(((v - -40.0) / 7))))) / qt
        v = v - 10
        return mInf, mTau, hInf, hTau

    def update_states(self, states, dt, v, params):
        m = states['m_Ca_LVAst']
        h = states['h_Ca_LVAst']
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        new_m = exponential_euler(m, dt, mInf, mTau)
        new_h = exponential_euler(h, dt, hInf, hTau)
        return {
            "m_Ca_LVAst": new_m,
            "h_Ca_LVAst": new_h
            }

    def compute_current(self, states, v, params):
        m = states['m_Ca_LVAst']
        h = states['h_Ca_LVAst']
        gbar = params["gbar_Ca_LVAst"]
        E = params.get("E_ca", 140)
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        g = self.tadj * gbar * m**2 * h**1 
        return g * (v - E)

    def init_state(self, states, v, params, delta_t):
        mInf, mTau, hInf, hTau = self.compute_kinetic_variables(v)
        return {
            "m_Ca_LVAst": mInf,
            "h_Ca_LVAst": hInf
            }

