# python None/PCC_manager.py -N 1000 -k 1000 -code cpp

# PCC performance manager
# meant to extend the reach of the python data collector into this directory
# Just requires handling of -N and -code


import sys
import os

N = None
k = None
code = None
data = "synthetic"
for i in range(len(sys.argv)):
    if sys.argv[i] == "-N":
        N = sys.argv[i+1]
    elif sys.argv[i] == "-k":
        k = sys.argv[i+1]
    elif sys.argv[i] == "-code":
        code = sys.argv[i+1]
    # Possible TODO: new data here

assert N is not None, "PCC manager requires N to be set (ex. -N 1000)"
assert k is not None, "PCC manager requires k to be set (ex. -N 100)"
assert code is not None, "PCC manager requires code to be set (ex. -code cpp)"


work_path = f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients"
datafile = f"{work_path}/synthetic_data/sample_{N}_{k}.csv"

if not os.path.exists(datafile) and code not in ["dplasma", "syrk_base"]:
    print(f"datafile {datafile} does not exist. Making it")
    make_datafile_cmd = f"python {work_path}/generate_synthetic.py {N} {k} {work_path}/synthetic_data/sample.csv"
    os.system(make_datafile_cmd)
    print(f"written file {datafile}")

"""
if not os.path.exists("split_sample_0_0.csv") and code == "dplasma":
    print("will have to make split samples for this file as well")
    make_dplasma_cmd = f"python {work_path}/file_to_tiles.py {datafile} 200"
    os.system(make_dplasma_cmd)
    print(f"split into smaller subfiles for dplasma")
"""

if code == "cpp":
    os.system(f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/parallel_pearson3 {datafile} -m")
elif code == "omp_cpp":
    os.system(f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/omp_parallel_pearson3 {datafile} -m")
elif code == "pandas":
    os.system(f"python /lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/pearson_pandas.py {datafile} -m")
elif code == "polars":
    os.system(f"python /lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/pearson_polars.py {datafile} -m {N} {k}")
elif code == "dplasma":
    os.system(f"rm -rf /lustre/isaac24/proj/UTK0348/mishler/python-data-collector/split_timing_data/")
    os.system(f"mkdir /lustre/isaac24/proj/UTK0348/mishler/python-data-collector/split_timing_data/")
    os.system(f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/build_dplasma/tests/testing_dsyrk_pcctest -N {N} -K {k} -u u")
    os.system(f"python /lustre/isaac24/proj/UTK0348/mishler/python-data-collector/pcc_post_time_parser.py")
elif code == "syrk_base":
    os.system(f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/build_dplasma/tests/testing_dsyrk -N {N} -K {k} -u u")
