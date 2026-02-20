# Discover Jaxley Parameter Names
## Find the correct parameter names for your Jaxley version

import jaxley as jx
from jaxley.channels import Na, K, Leak


print("="*60)
print("DISCOVERING JAXLEY PARAMETER NAMES")
print("="*60)

# Create a compartment
comp = jx.Compartment()
print("\n1. Created bare compartment")
print("   Available parameters:")
for col in comp.nodes.columns:
    print(f"     - {col}")

# Insert Leak channel
comp.insert(Leak())
print("\n2. After inserting Leak channel")
print("   Available parameters:")
for col in comp.nodes.columns:
    print(f"     - {col}")

# Show current values
print("\n3. Current parameter values:")
print(comp.nodes)

print("\n" + "="*60)
print("Copy the exact parameter names from above!")
print("="*60)