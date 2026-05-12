# file to tiles
# an initial draft; a clunky attempt to get a large file into files
# that contain only 200x200 data for PaRSEC to read easily.

import sys
import os
import time



time_start = time.perf_counter()

if len(sys.argv) < 2:
    print("error: usage is `python file_to_tiles.py <file>`")
    exit(0)

if sys.argv[1][-4:] != ".csv":
    print(f"error: only csvs. Accepted. Your file was {sys.argv[1]}")
    exit(0)

f = open(sys.argv[1], "r")
first_line = f.readline()
assert first_line != "", "Error, blank input file"
ndatalines = 0
while True:
    fline = f.readline()
    if fline == "":
        break
    else:
        ndatalines += 1
f.close()
K = len(first_line.split(',')) - 1
N = ndatalines

tilesize = 200

if len(sys.argv) > 2:
    tilesize = int(sys.argv[2])
    print(f"detected tilesize arg: setting tilesize to {tilesize}")

if not os.path.exists("split_input_data/"):
    print("making directory `split_input_data`, since it doesn't exist yet")
    os.system("mkdir split_input_data")

ntiles = (N+tilesize-1)//tilesize
ktiles = (K+tilesize-1)//tilesize

# print(f"N={N} K={K} ntiles={ntiles} ktiles={ktiles}")

# sf: source file
sf = open(sys.argv[1], "r")
sf.readline() # first line is out


for t in range(ntiles):
    # go one set of tiles at a time to not overload memory

    # tf_text: tile file text
    tf_text = ["" for i in range(ktiles)]

    datalines = []
    for r in range(t*tilesize, min((t+1)*tilesize, N)):
        datalines.append(sf.readline())

    for i in range(len(datalines)):
        data = datalines[i].split(',')[1:]
        for j in range(ktiles):
            tf_text[j] += ",".join(data[j*tilesize:(j+1)*tilesize])
            tf_text[j] += '\n'
    
    for j in range(ktiles):
        original_fname = sys.argv[1]
        # new_fname = "split_"+original_fname[:-4]+f"_{i}_{j}.csv"
        new_fname = "split_input_data/split_sample"+f"_{t}_{j}.csv"
        # df: dest file
        df = open(new_fname, "w")
        df.write(tf_text[j])
        df.close()

sf.close()

time_end = time.perf_counter()

print(f"wrote {ntiles}x{ktiles}={ntiles*ktiles} files to split_input_data/")
print(f"elapsed write time: {time_end-time_start}")
