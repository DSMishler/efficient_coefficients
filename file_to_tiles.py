# file to tiles
# an initial draft; a clunky attempt to get a large file into files
# that contain only 200x200 data for PaRSEC to read easily.

import sys


if len(sys.argv) < 2:
    print("error: usage is `python file_to_tiles.py <file>`")
    exit(0)

if sys.argv[1][-4:] != ".csv":
    print(f"error: only csvs. Accepted. Your file was {sys.argv[1]}")
    exit(0)

f = open(sys.argv[1], "r")
ftext = f.read()
lines = ftext.split('\n')
K = len(lines[0].split(',')) - 1
N = len(lines) - 2

tilesize = 2

ntiles = (N+tilesize-1)//tilesize
ktiles = (K+tilesize-1)//tilesize

# print(f"N={N} K={K} ntiles={ntiles} ktiles={ktiles}")

# tf_text: tile file text
tf_text = [["" for i in range(ktiles)] for j in range(ntiles)]

# now sort out the original text into tf text
datalines = lines[1:]

for i in range(N):
    which_row_tile = i//tilesize
    data = datalines[i].split(',')[1:]
    for j in range(ktiles):
        tf_text[which_row_tile][j] += ",".join(data[j*tilesize:(j+1)*tilesize])
        tf_text[which_row_tile][j] += '\n'

for i in range(ntiles):
    for j in range(ktiles):
        original_fname = sys.argv[1]
        # new_fname = "split_"+original_fname[:-4]+f"_{i}_{j}.csv"
        new_fname = "split_"+"sample"+f"_{i}_{j}.csv"
        f = open(new_fname, "w")
        f.write(tf_text[i][j])
        f.close()
