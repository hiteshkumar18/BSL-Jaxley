import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class NaTs2_t(Channel):
    def __init__(self, name=None):
        # Mandatory for Jaxley v0.8+
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gNaTs2_tbar": 0.00001,  # S/cm2
            "ena": 50.0              # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ina"

    def update_states(self, states, delta_t, v, params):
        # Q10 Temperature scaling: qt = 2.3^((34-21)/10)
        qt = 2.3**(13.0 / 10.0)
        
        # Singularity protection for m rates at v = -32 (shifted by 6 from -38)
        v_m = jnp.where(v == -32.0, v + 0.0001, v)
        mAlpha = (0.182 * (v_m + 32.0)) / (1.0 - jnp.exp(-(v_m + 32.0) / 6.0))
        mBeta  = (0.124 * (-v_m - 32.0)) / (1.0 - jnp.exp(-(-v_m - 32.0) / 6.0))
        
        # Singularity protection for h rates at v = -60 (shifted by 6 from -66)
        v_h = jnp.where(v == -60.0, v + 0.0001, v)
        hAlpha = (-0.015 * (v_h + 60.0)) / (1.0 - jnp.exp((v_h + 60.0) / 6.0))
        hBeta  = (-0.015 * (-v_h - 60.0)) / (1.0 - jnp.exp((-v_h - 60.0) / 6.0))
        
        # Apply Q10 to rates (effectively scaling tau)
        mAlpha_q, mBeta_q = mAlpha * qt, mBeta * qt
        hAlpha_q, hBeta_q = hAlpha * qt, hBeta * qt
        
        # Exponential Euler update
        new_m = solve_gate_exponential(states["m"], delta_t, mAlpha_q, mBeta_q)
        new_h = solve_gate_exponential(states["h"], delta_t, hAlpha_q, hBeta_q)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT: gNaTs2_t = gNaTs2_tbar * m^3 * h
        gNa = params["gNaTs2_tbar"] * (states["m"]**3) * states["h"]
        return gNa * (v - params["ena"])

    def init_state(self, v, params):
        v_m = jnp.where(v == -32.0, v + 0.0001, v)
        mAlpha = (0.182 * (v_m + 32.0)) / (1.0 - jnp.exp(-(v_m + 32.0) / 6.0))
        mBeta  = (0.124 * (-v_m - 32.0)) / (1.0 - jnp.exp(-(-v_m - 32.0) / 6.0))
        
        v_h = jnp.where(v == -60.0, v + 0.0001, v)
        hAlpha = (-0.015 * (v_h + 60.0)) / (1.0 - jnp.exp((v_h + 60.0) / 6.0))
        hBeta  = (-0.015 * (-v_h - 60.0)) / (1.0 - jnp.exp((-v_h - 60.0) / 6.0))
        
        return {
            "m": mAlpha / (mAlpha + mBeta),
            "h": hAlpha / (hAlpha + hBeta)
        }
