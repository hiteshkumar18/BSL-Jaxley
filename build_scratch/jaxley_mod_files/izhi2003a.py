import jax.numpy as jnp
from jaxley.channels import Channel

class Izhi2003a(Channel):
    def __init__(self, name=None):
        self.current_is_in_mA_per_cm2 = True
        super().__init__(name)
        
        # PARAMETER block
        self.channel_params = {
            "a": 0.02,
            "b": 0.2,
            "c": -65.0,
            "d": 2.0,
            "f": 5.0,
            "g": 140.0,
            "Iin": 10.0,
            "thresh": 30.0
        }
        
        # STATE block
        # In Jaxley, 'v' is handled by the cell, but Izhikevich 
        # needs an internal state 'u' for recovery.
        self.channel_states = {
            "u": -13.0  # Initialized as b * V (0.2 * -65)
        }
        
        self.current_name = "i_izhi"

    def update_states(self, states, delta_t, v, params, **kwargs):
        u = states["u"]
        
        # 1. Handle the Reset (The 'NET_RECEIVE' logic in JAX)
        # If the voltage crossed threshold in the PREVIOUS step:
        # Note: In a multicompartment context, this is usually applied 
        # only to the soma or a single-point neuron.
        was_spiking = v >= params["thresh"]
        
        # Update u: u' = a*(b*V - u)
        du = params["a"] * (params["b"] * v - u)
        u_next = u + delta_t * du
        
        # Apply the discrete jump: if spike, u = u + d
        u_final = jnp.where(was_spiking, u_next + params["d"], u_next)
        
        return {"u": u_final}

    def compute_current(self, states, v, params, **kwargs):
        """
        In Jaxley, we treat the Izhikevich terms as a 'negative current' 
        to override the passive membrane equation.
        V' = 0.04*V^2 + 5*V + 140 - u + Iin
        """
        u = states["u"]
        
        # The 'current' here is the sum of terms that change V
        # We return it such that it integrates correctly into the Jaxley solver
        # Jaxley solves: C dv/dt = -g_leak(v-e) + I_external - I_channel
        # So we return the NEGATIVE of the Izhikevich rhs to match.
        
        izh_rhs = 0.04 * (v**2) + params["f"] * v + params["g"] - u + params["Iin"]
        
        # Hard reset for Voltage:
        # If v > threshold, we force a massive current to pull it to 'c'
        # or handle it via a custom wrapper. 
        # For simplicity in this template, we return the RHS terms:
        return -izh_rhs 

    def init_state(self, v, params, **kwargs):
        # INITIAL block: u = b * V
        return {"u": params["b"] * v}
