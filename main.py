import pandas as pd
import numpy as np
import vtk

print("pandas:", pd.__version__)
print("numpy:", np.__version__)
print("VTK:", vtk.vtkVersion.GetVTKVersion())

demo = pd.read_sas(
    "data/DEMO_L.XPT",
    format="xport"
)

print(demo.head())
print(demo.columns)