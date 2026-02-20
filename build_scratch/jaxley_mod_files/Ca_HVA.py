import jax.numpy as jnp
from jaxley.channels import Channel
from jaxley.solver_gate import solve_gate_exponential

class Ca_HVA(Channel):
    def __init__(self, name=None):
        # 1. This flag MUST be set before super().__init__
        self.current_is_in_mA_per_cm2 = True 
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "gCa_HVAbar": 0.00001,  # S/cm2
            "eca": 120.0            # mV
        }
        
        # STATE block
        self.channel_states = {
            "m": 0.0,
            "h": 0.0
        }
        
        self.current_name = "ica"


    def update_states(self, states, delta_t, v, params):
        # Handle the singularity at v = -27
        # NEURON code: if (v == -27) { v = v + 0.0001 }
        v_safe = jnp.where(v == -27.0, v + 0.0001, v)
        
        # mAlpha logic
        mAlpha = (0.055 * (-27.0 - v_safe)) / (jnp.exp((-27.0 - v_safe) / 3.8) - 1.0)
        mBeta  = 0.94 * jnp.exp((-75.0 - v_safe) / 17.0)
        
        # hAlpha logic
        hAlpha = 0.000457 * jnp.exp((-13.0 - v_safe) / 50.0)
        hBeta  = 0.0065 / (jnp.exp((-v_safe - 15.0) / 28.0) + 1.0)
        
        # Update m and h using Exponential Euler (matching NEURON's cnexp)
        new_m = solve_gate_exponential(states["m"], delta_t, mAlpha, mBeta)
        new_h = solve_gate_exponential(states["h"], delta_t, hAlpha, hBeta)
        
        return {"m": new_m, "h": new_h}

    def compute_current(self, states, v, params):
        # BREAKPOINT block: gCa = gCa_HVAbar * m^2 * h
        gCa = params["gCa_HVAbar"] * (states["m"]**2) * states["h"]
        return gCa * (v - params["eca"])

    def init_state(self, v, params):
        """Standard INITIAL block logic to set steady-state values."""
        v_safe = jnp.where(v == -27.0, v + 0.0001, v)
        
        mAlpha = (0.055 * (-27.0 - v_safe)) / (jnp.exp((-27.0 - v_safe) / 3.8) - 1.0)
        mBeta  = 0.94 * jnp.exp((-75.0 - v_safe) / 17.0)
        
        hAlpha = 0.000457 * jnp.exp((-13.0 - v_safe) / 50.0)
        hBeta  = 0.0065 / (jnp.exp((-v_safe - 15.0) / 28.0) + 1.0)
        
        return {
            "m": mAlpha / (mAlpha + mBeta),
            "h": hAlpha / (hAlpha + hBeta)
        }
