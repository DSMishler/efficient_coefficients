# reads in a CSV, and writes an output file that is column-major
# for easy reading by DPLASMA PCC parsers.

import sys
import os
import time
import numpy as np



time_start = time.perf_counter()

if len(sys.argv) < 2:
    print("error: usage is `python file_to_tiles.py <file>`")
    exit(0)

if sys.argv[1][-4:] != ".csv":
    print(f"error: only csvs. Accepted. Your file was {sys.argv[1]}")
    exit(0)

sf = open(sys.argv[1], "r")
first_line = sf.readline()
assert first_line != "", "Error, blank input file"


tilesize = 200
K = len(first_line.split(',')) - 1
ktiles = (K+tilesize-1)//tilesize

if len(sys.argv) > 2:
    tilesize = int(sys.argv[2])
    print(f"detected tilesize arg: setting tilesize to {tilesize}")

file_continues = True


while file_continues:
    flines = []
    newline = sf.readline()
    if ',' not in newline:
        file_continues = False
        break
    else:
        flines.append(newline[newline.index(',')+1:])
sf.close()

of = open("PCC_data.bytes", "wb")
if flines == []:
    printf("something went wrong. This file is empty!")
else:
    # now vstack everything
    tilerow = np.vstack([np.fromstring(line, sep=",", dtype=np.float64)
                        for line in flines])
    of.write(tilerow.tobytes(order="F"))

of.close()

time_end = time.perf_counter()
print(f"elapsed: {time_end-time_start}")
