import pandas as pd
import sys
import time

if len(sys.argv) != 3:
    print(f"usage: python python_pearson.py <input_file> <mode>")
    exit()

input_file = sys.argv[1]
mode = None
if sys.argv[2][1] == "m":
    mode = "matrix"
elif sys.argv[2][1] == "h":
    mode = "histogram"
    exit()

time_start = time.perf_counter()

df = pd.read_csv(input_file, index_col=0).transpose()

time_t1 = time.perf_counter()

corrs = df.corr()

time_t2 = time.perf_counter()

corrs.round(3).to_csv("pandas_python_test_write.csv")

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
