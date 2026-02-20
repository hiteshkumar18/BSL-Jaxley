import numpy as np
import matplotlib.pyplot as plt
import os

import dendrotweaks as dd
print(dd.__version__)

os.makedirs('examples', exist_ok=True)
if not os.listdir('examples/'):
    print("Downloading example data...")
    dd.download_example_data('examples')

from dendrotweaks.biophys.io import MODFileConverter

converter = MODFileConverter()

path_to_mod_file = "/global/u2/h/hitesh/jaxley_tutorial/modfiles/Ca.mod"
path_to_python = "examples_new/Templates/Ca.py"
path_to_template = os.path.join('examples', 'Templates', 'jaxley.py')

converter.convert(path_to_mod_file, path_to_python, path_to_template)
