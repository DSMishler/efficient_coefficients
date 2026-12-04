# reads in a file full of doubles in row-major format.
# That represent the lower triangle of a correlation matrix,
# Then outputs a CSV file as the full matrix


import sys
import os
import time
import numpy as np
import math


time_start = time.perf_counter()

bytes_fname = "PCC_output.bytes"
csv_fname = "PCC_output.csv"

if len(sys.argv) == 3:
    bytes_fname = sys.argv[1]
    csv_fname = sys.argv[2]

if bytes_fname[-6:] != ".bytes":
    print(f"only '.bytes' files allowed. {bytes_fname} given. Stop.")
    exit()
if csv_fname[-4:] != ".csv":
    print(f"only csv files allowed. {csv_fname} given. Stop.")
    exit()

fsize = os.stat("PCC_output.bytes").st_size
num_entries = fsize//8
# n < sqrt(n**2+n) < sqrt((n+1)**2),
# and n**2+n = 2T
# where n=num_rows, T=num_entries
# (because n*(n+1)/2=T)
n_rows = math.floor((2*num_entries)**0.5)
# which is also equal to n_columns
n_cols = n_rows


compressed_file = np.memmap(bytes_fname, dtype=np.float64, mode="r")

of = open(csv_fname, mode="w")

# We can get all the elements in a row by going according to the plus-signs
# X----
# XX---
# +++--
# XX+X-
# XX+XX

for i in range(n_rows):
    row_i = np.empty(n_cols, dtype=np.float64)

    #sbfi: starting bytes file index
    sbfi = (i)*(i+1)//2
    row_i[0:i+1] = compressed_file[sbfi:sbfi+i+1]

    for j in range(i+1, n_cols):
        # jfi: j's file index
        # to get it: you go to the j-th row, but access the i-th element
        jfi = (j)*(j+1)//2 + i
        row_i[j] = compressed_file[jfi]

    strline = ",".join(format(x, ".4g") for x in row_i) + "\n"
    of.write(strline)


of.close()


time_end = time.perf_counter()
print(f"read doubles from '{bytes_fname}' and wrote '{csv_fname}'")
print(f"elapsed: {time_end-time_start}")
