# python None/PCC_manager.py -N 1000 -k 1000 -code cpp

# PCC performance manager
# meant to extend the reach of the python data collector into this directory
# Just requires handling of -N and -code


import sys
import os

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

assert N is not None, "PCC manager requires N to be set (ex. -N 1000)"
assert k is not None, "PCC manager requires k to be set (ex. -N 100)"
assert code is not None, "PCC manager requires code to be set (ex. -code cpp)"
assert data is not None, "PCC manager requires data to be set (ex. -data synthetic)"


work_path = f"/lustre/isaac24/proj/UTK0348/mishler/efficient_coefficients"


if code in ["dplasma"]:
    typefilename = "/lustre/isaac24/proj/UTK0348/mishler/python-data-collector/split_input_data/datatype.txt"
    typefile = open(typefilename)
    datatype = typefile.read()
    typefile.close()
    if datatype == data:
        print(f"data is present for datatype '{data}'")
        pass # we are all set. No need to do anything else.
    else:
        print(f"requested datatype '{data}', but type currently loaded is '{datatype}'")
        print("will be changing the datatype. This may take a while.")
        os.system("rm split_input_data/*")
        typefile = open(typefilename, "w")
        typefile.write(data)
        typefile.close()
        if data == "proteomic":
            os.system(f"python {work_path}/file_to_tiles.py {work_path}/proteomics_data/GDS1439_prostate_cancer_progression.csv")
        elif data == "text":
            os.system(f"python {work_path}/file_to_tiles.py {work_path}/text_data/dense_text_data.csv")
        elif data == "synthetic":
            os.system(f"python {work_path}/generate_synthetic.py {50000} {50000} {work_path}/synthetic_data/sample.csv")
            os.system(f"python {work_path}/file_to_tiles.py {work_path}/synthetic_data/sample_50000_50000.csv")
        else:
            assert False, f"data {data} unrecognized type"



else:
    if data == "synthetic":

        datafile = f"{work_path}/synthetic_data/sample_{N}_{k}.csv"
    
        if not os.path.exists(datafile):
            print(f"datafile {datafile} does not exist. Making it")
            make_datafile_cmd = f"python {work_path}/generate_synthetic.py {N} {k} {work_path}/synthetic_data/sample.csv"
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
            make_datafile_cmd = f"python {work_path}/slice_csv.py {datafile_main} {N} {k} {work_path}/data/prostate.csv"
            os.system(make_datafile_cmd)
            print(f"written file {datafile}")
        pass
    elif data == "text":
        datafile_main = f"{work_path}/text_data/dense_text_data.csv"
        datafile = f"{work_path}/data/text_{N}_{k}.csv"
        if not os.path.exists(datafile):
            print(f"datafile {datafile} does not exist. Making it")
            make_datafile_cmd = f"python {work_path}/slice_csv.py {datafile_main} {N} {k} {work_path}/data/text.csv"
            os.system(make_datafile_cmd)
            print(f"written file {datafile}")
    else:
        assert False, f"data {data} unrecognized type"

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
