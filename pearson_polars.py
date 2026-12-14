import polars as pl
import numpy as np
import sys
import time

if len(sys.argv) != 5:
    print(f"usage: python pearson_polars.py <input_file> <mode> <N> <k>")
    exit()


input_file = sys.argv[1]
mode = None
# for m or -m
if sys.argv[2][0] == "m" or sys.argv[2][1] == "m":
    mode = "matrix"
elif sys.argv[2][0] == "h" or sys.argv[2][1] == "h":
    mode = "histogram"
    exit()
N = int(sys.argv[3])
k = int(sys.argv[4])

time_start = time.perf_counter()

# previously, what would need done is to read in the csv and then transpose.
# Well, the CSV was row-major, so we can get away with reading in the
# column-major data, and then just not transposing
indata = np.fromfile(input_file, dtype=np.float64)
# fact check
if indata.size != N*k:
    print(f"error! given file of size {indata.size} but expect {N}*{k}")
    exit(0)
indata = indata.reshape(k,N)
df = pl.from_numpy(indata)
# print(df.shape)
# print(df)

"""
df = pl.read_csv(input_file, has_header=False, skip_rows=1, columns=[i+1 for i in range(k)], n_rows=N)
# drop the first row and column
# df = df.slice(1)
# df = df.drop(df.columns[0])
df = df.transpose()
# df = df.cast({df.columns[i]: pl.Float64 for i in range(len(df.columns))})
"""

time_t1 = time.perf_counter()

corrs = df.corr()

time_t2 = time.perf_counter()

# corrs.with_columns(pl.all().round(3)).write_csv("polars_python_test_write.csv")

# the correlations matrix is symmetric, so even though we're writing a lower
# triangle, we can still go ahead and pull from the upper

of = open("polars_python_test_write.bytes", "wb")
for i in range(N):
    rowdoubles = corrs.select(f"column_{i}").cast(pl.Float64).to_numpy(order="c")
    of.write(rowdoubles[:i+1].astype(np.float64, copy=False).tobytes(order="C"))
of.close()

time_end = time.perf_counter()


time_input = time_t1 - time_start
time_compute = time_t2 - time_t1
time_output = time_end - time_t2
time_total = time_end - time_start

print(f"size_n: {df.shape[1]}")
print(f"size_k: {df.shape[0]}")
print(f"time_input:   {time_input}")
print(f"time_compute: {time_compute}")
print(f"time_output:  {time_output}")
print(f"time_total:   {time_total}")
