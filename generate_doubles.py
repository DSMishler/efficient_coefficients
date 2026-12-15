import os
import sys
import numpy as np

import time
time_start = time.perf_counter()

outfile = "PCC_data.bytes"


if len(sys.argv) < 3:
    print(sys.argv)
    print("error: usage is `python generate_doubles.py <N> <k> <opt:output_fname>`")
    print(f"output fname is defaulted to {outfile}")
    exit(0)

N = int(sys.argv[1])
k = int(sys.argv[2])
if len(sys.argv) == 4:
    outfile = sys.argv[3]


np.random.seed(12345) # for reproducibility
fdata = np.random.normal(size=N*k)

f = open(outfile, "wb")

f.write(fdata.tobytes()) # no need to worry about order, it's all random anyway

f.close()

time_end = time.perf_counter()
print(f"elapsed: {time_end-time_start}")
