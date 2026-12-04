# python None/PCC_manager.py -N 1000 -k 1000 -code cpp

# PCC performance manager
# meant to extend the reach of the python data collector into this directory
# Just requires handling of -N and -code

w_python = "python" # in case a version needs specified (e.g. python3.11)

work_path = f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients"
pdc_path = f"/lustre/isaac24/proj/UTK0348/mishler/python-data-collector"

import sys
import os

MAX_N = 50000
MAX_K = 50000

N = None
k = None
code = None
data = None
for i in range(len(sys.argv)):
    if sys.argv[i] == "-N":
        N = sys.argv[i+1]
    elif sys.argv[i] == "-k":
        k = sys.argv[i+1]
    elif sys.argv[i] == "-code":
        code = sys.argv[i+1]
    elif sys.argv[i] == "-data":
        data = sys.argv[i+1]
    # Possible TODO: new data here

# fmn = open(f"{work_path}/mzz_max_N.txt")
# MAX_N = int(fmn.read())
# fmn.close()
# fmk = open(f"{work_path}/mzz_max_K.txt")
# MAX_K = int(fmk.read())
# fmk.close()

assert N is not None, "PCC manager requires N to be set (ex. -N 1000)"
assert k is not None, "PCC manager requires k to be set (ex. -N 100)"
assert code is not None, "PCC manager requires code to be set (ex. -code cpp)"
assert data is not None, "PCC manager requires data to be set (ex. -data synthetic)"
assert MAX_N is not None, "PCC manager could not find MAX_N file (should have been set by overarching proc spawner)"
assert MAX_K is not None, "PCC manager could not find MAX_K file (should have been set by overarching proc spawner)"



typefilename = f"{pdc_path}/split_input_data/datatype.txt"

if not os.path.exists(f"{pdc_path}/split_input_data/"):
    os.mkdir(f"{pdc_path}/split_input_data/")
    typefile = open(typefilename, "w")
    typefile.write("mismatch"+data)
    typefile.close()
if not os.path.exists(f"{pdc_path}/split_timing_data/"):
    os.mkdir(f"{pdc_path}/split_timing_data/")
if not os.path.exists(f"{pdc_path}/split_output_data/"):
    os.mkdir(f"{pdc_path}/split_output_data/")
if not os.path.exists(f"{work_path}/synthetic_data/"):
    os.mkdir(f"{work_path}/synthetic_data/")

if code in ["dplasma", "polars"]:
    dim_filename = "/lustre/isaac24/proj/UTK0348/mishler/python-data-collector/mzz_datadims.txt"
    try:
        dim_file = open(dim_filename)
        dims = dim_file.read()
        dim_file.close()
    except FileNotFoundError:
        dims = "none"
    desired_dims = str(N)+","+str(k)
    if dims == desired_dims:
        print(f"data is present for dimensions '{dims}'")
        pass # we are all set. No need to do anything else.
    else:
        print(f"requested dimensions '{desired_dims}', but type currently loaded is '{dims}'")
        print("will be making a new file. This may take a while.")
        dim_file = open(dim_filename, "w")
        dim_file.write(desired_dims)
        dim_file.close()
        if data == "proteomic":
            printf("ERROR: this is unsupported: you'll have to do more coding!")
            os.system(f"python {work_path}/file_to_tiles.py {work_path}/proteomics_data/GDS1439_prostate_cancer_progression.csv")
        elif data == "text":
            printf("ERROR: this is unsupported: you'll have to do more coding!")
            os.system(f"python {work_path}/file_to_tiles.py {work_path}/text_data/dense_text_data.csv")
        elif data == "synthetic":
            # os.system(f"python {work_path}/generate_synthetic.py {N} {k} {work_path}/synthetic_data/sample.csv")
            # os.system(f"python {work_path}/csv_to_doubles.py {work_path}/synthetic_data/sample_{N}_{k}.csv")
            os.system(f"python {work_path}/generate_doubles.py {N} {k} PCC_data.bytes")
            # os.system(f"python {work_path}/file_to_tiles.py {work_path}/synthetic_data/sample_{MAX_N}_{MAX_K}.csv")
        else:
            assert False, f"data {data} unrecognized type"



else:
    if data == "synthetic":

        datafile = f"{work_path}/synthetic_data/sample_{N}_{k}.csv"
        # datafile = "PCC_data.bytes"
    
        if not os.path.exists(datafile):
            # print(f"this datafile should exist! stopping on N={N},k={k}")
            # exit(0)
            print(f"datafile {datafile} does not exist. Making it")
            make_datafile_cmd = f"{w_python} {work_path}/generate_synthetic.py {N} {k} {work_path}/synthetic_data/sample.csv"
            os.system(make_datafile_cmd)
            print(f"written file {datafile}")
    elif data == "prostate":
        # the file can just handle it being too big. Shrinking it is only needed
        # for purposes of reading

        # datafile = f"{work_path}/proteomics_data/GDS1439_prostate_cancer_progression.csv"
    
        datafile_main = f"{work_path}/proteomics_data/GDS1439_prostate_cancer_progression.csv"
        datafile = f"{work_path}/data/prostate_{N}_{k}.csv"
        if not os.path.exists(datafile):
            print(f"datafile {datafile} does not exist. Making it")
            make_datafile_cmd = f"{w_python} {work_path}/slice_csv.py {datafile_main} {N} {k} {work_path}/data/prostate.csv"
            os.system(make_datafile_cmd)
            print(f"written file {datafile}")
        pass
    elif data == "text":
        datafile_main = f"{work_path}/text_data/dense_text_data.csv"
        datafile = f"{work_path}/data/text_{N}_{k}.csv"
        if not os.path.exists(datafile):
            print(f"datafile {datafile} does not exist. Making it")
            make_datafile_cmd = f"{w_python} {work_path}/slice_csv.py {datafile_main} {N} {k} {work_path}/data/text.csv"
            os.system(make_datafile_cmd)
            print(f"written file {datafile}")
    else:
        assert False, f"data {data} unrecognized type"

"""
if not os.path.exists("split_sample_0_0.csv") and code == "dplasma":
    print("will have to make split samples for this file as well")
    make_dplasma_cmd = f"{w_python} {work_path}/file_to_tiles.py {datafile} 200"
    os.system(make_dplasma_cmd)
    print(f"split into smaller subfiles for dplasma")
"""

if code == "cpp":
    os.system(f"{work_path}/parallel_pearson3 {datafile} -m")
elif code == "omp_cpp":
    os.system(f"{work_path}/omp_parallel_pearson3 {datafile} -m")
elif code == "pandas":
    os.system(f"{w_python} {work_path}/pearson_pandas.py {datafile} -m")
elif code == "polars":
    os.system(f"python /lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/pearson_polars.py PCC_data.bytes -m {N} {k}")
elif code == "dplasma":
    os.system(f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients/build_dplasma/tests/testing_dsyrk_pcctest -N {N} -K {k} -u u")
    os.system(f"python /lustre/isaac24/proj/UTK0348/mishler/python-data-collector/pcc_post_time_parser.py")
elif code == "syrk_base":
    os.system(f"{work_path}/build_dplasma/tests/testing_dsyrk -N {N} -K {k} -u u")
