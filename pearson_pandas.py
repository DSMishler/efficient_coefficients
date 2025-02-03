import pandas as pd
import sys
import time

if len(sys.argv) < 2:
    print(f"usage: python python_pearson.py <input_file>")
    exit()

input_file = sys.argv[1]

time_start = time.perf_counter()

df = pd.read_csv(input_file, index_col=0).transpose()

time_t1 = time.perf_counter()

corrs = df.corr()

time_t2 = time.perf_counter()

corrs.to_csv("pandas_python_test_write.csv")

time_end = time.perf_counter()


time_input = time_t1 - time_start
time_compute = time_t2 - time_t1
time_output = time_end - time_t2
time_total = time_end - time_start

print(f"time_total:   {time_total}")
print(f"time_input:   {time_input}")
print(f"compute time: {time_compute}")
print(f"output time:  {time_output}")
