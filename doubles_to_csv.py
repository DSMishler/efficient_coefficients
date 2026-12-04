# reads in a file full of doubles in column-major format.
# Then outputs a CSV file as the full matrix


import sys
import os
import time
import numpy as np
import math


time_start = time.perf_counter()

if len(sys.argv) < 5:
    print("usage: python doubles_to_csv.py <doubles_file> <output_file> <n_rows> <n_cols>")
    exit(0)

bytes_fname = sys.argv[1]
if bytes_fname[-6:] != ".bytes":
    print(f"only '.bytes' files allowed. {bytes_fname} given. Stop.")
    exit()
out_fname = sys.argv[2]
if out_fname[-4:] != ".csv":
    print(f"only csv files allowed. {out_fname} given. Stop.")
    exit()
n_rows = int(sys.argv[3])
n_cols = int(sys.argv[4])



fsize = os.stat(bytes_fname).st_size
num_entries = fsize//8
if n_rows*n_cols != num_entries:
    print(f"detected {num_entries} doubles in {out_fname}.")
    print(f"however, you provided {n_rows} rows x {n_cols} columns. Stop.")
    exit(0)

compressed_file = np.memmap(bytes_fname, dtype=np.float64, mode="r")


of = open(out_fname, mode="w")

# We can get all the elements in a row by going according to the plus-signs
# X----
# XX---
# +++--
# XX+X-
# XX+XX

for i in range(n_rows):
    row_i = np.empty(n_cols, dtype=np.float64)

    #sbfi: starting bytes file index
    sbfi = i

    for j in range(n_cols):
        # jfi: j's file index
        jfi = sbfi + j*n_rows
        row_i[j] = compressed_file[jfi]

    strline = ",".join(format(x, ".4g") for x in row_i) + "\n"
    of.write(strline)


of.close()


time_end = time.perf_counter()
print(f"elapsed: {time_end-time_start}")
