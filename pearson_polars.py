import polars as pl
import sys
import time

if len(sys.argv) != 5:
    print(f"usage: python python_pearson.py <input_file> <mode> <N> <k>")
    exit()


input_file = sys.argv[1]
mode = None
if sys.argv[2][1] == "m":
    mode = "matrix"
elif sys.argv[2][1] == "h":
    mode = "histogram"
    exit()
N = int(sys.argv[3])
k = int(sys.argv[4])

time_start = time.perf_counter()

df = pl.read_csv(input_file, has_header=False, skip_rows=1, columns=[i+1 for i in range(k)], n_rows=N)
# drop the first row and column
# df = df.slice(1)
# df = df.drop(df.columns[0])
df = df.transpose()
# df = df.cast({df.columns[i]: pl.Float64 for i in range(len(df.columns))})

time_t1 = time.perf_counter()

corrs = df.corr()

time_t2 = time.perf_counter()

corrs.with_columns(pl.all().round(3)).write_csv("polars_python_test_write.csv")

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
