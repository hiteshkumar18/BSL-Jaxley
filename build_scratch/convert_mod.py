import dendrotweaks as dd
from dendrotweaks.biophys.io import MODFileConverter
# For a single file
out_path = "/global/homes/h/hitesh/build_scratch/jaxley_mod_files/NaTa_t.py"
input_mod = "/global/homes/h/hitesh/build_scratch/modfiles/NaTa_t.mod"
converter = MODFileConverter()
converter.convert_to_jaxley(output_file=out_path)
# For multiple files, you can loop or convert individually
# It will use a Jinja template to build the Jaxley Class structure
