# python None/PCC_manager.py -N 1000 -code original

# PCC performance manager
# meant to extend the reach of the python data collector into this directory
# Just requires handling of -N and -code


import sys
import os

N = None
code = None
data = "synthetic"
for i in range(len(sys.argv)):
    if sys.argv[i] == "-N":
        N = sys.argv[i+1]
    elif sys.argv[i] == "-code":
        code = sys.argv[i+1]
    # Possible TODO: new data here

assert N is not None, "PCC manager requires N to be set (ex. -N 1000)"
assert code is not None, "PCC manager requires code to be set (ex. -code cpp)"


datafile = f"/lustre/isaac/proj/UTK0348/mishler/efficient_coefficients/synthetic_data/sample_{N}.csv"

if code == "cpp":
    os.system(f"/lustre/isaac/proj/UTK0348/mishler/efficient_coefficients/pearson3 {datafile} -m")
elif code == "pandas":
    os.system(f"python /lustre/isaac/proj/UTK0348/mishler/efficient_coefficients/pearson_pandas.py {datafile} -m")
