import importlib.util
import os
import sys

project_dir = os.path.abspath("..")
sys.path.insert(0, project_dir)

module_path = os.path.join(project_dir, "Pharmacy Management Systems.py")
spec = importlib.util.spec_from_file_location("pharmacy_management_system", module_path)
module = importlib.util.module_from_spec(spec)
sys.modules["pharmacy_management_system"] = module
spec.loader.exec_module(module)

project = "Pharmacy Management System"
author = "Sarah Nassri"
extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon"]
html_theme = "alabaster"
