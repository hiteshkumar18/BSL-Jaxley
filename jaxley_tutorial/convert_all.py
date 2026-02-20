# batch_convert_all.py
import os
import glob
from dendrotweaks.biophys.io import MODFileConverter

print("Converting all .mod files...")

converter = MODFileConverter()
template = "examples/Templates/jaxley.py"

# Create output directory
os.makedirs("jaxley_channels/converted", exist_ok=True)

# Get all .mod files
mod_files = glob.glob("/global/u2/h/hitesh/jaxley_tutorial/modfiles/*.mod")
print(f"Found {len(mod_files)} .mod files")

# Convert each one
for mod_file in mod_files:
    mod_name = os.path.basename(mod_file).replace('.mod', '')
    output_file = f"jaxley_channels/converted/{mod_name}.py"
    
    print(f"\nConverting {mod_name}...")
    try:
        converter.convert(mod_file, output_file, template)
        print(f"  ✓ Success: {output_file}")
    except Exception as e:
        print(f"  ✗ Failed: {e}")

print("\n✓ Conversion complete!")
print("Converted files in: jaxley_channels/converted/")