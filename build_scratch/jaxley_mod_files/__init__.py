import os
import importlib
import inspect
import jaxley as jx

def get_all_channels():
    """Scans all .py files in this folder and returns a list of Channel classes."""
    channels = []
    folder = os.path.dirname(__file__)
    
    for file in os.listdir(folder):
        if file.endswith(".py") and file != "__init__.py":
            module_name = f".{file[:-3]}"
            # Import the module relative to this package
            module = importlib.import_module(module_name, package=__package__)
            
            # Find all classes that inherit from jaxley.channels.Channel
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if issubclass(obj, jx.channels.Channel) and obj is not jx.channels.Channel:
                    channels.append(obj)
    return channels
