import polars as pl
import numpy as np
import sys
import time


if __name__ == "__main__":
    time_start = time.perf_counter()
    if len(sys.argv) < 5:
        print(f"usage: slice_csv.py <target> <N> <k> <output_fname>")
        print("<N> can be in the form of <min:max:step> (non-inclusive max)")
        print("<k> can be in the form of <min:max:step> (non-inclusive max)")
        exit()

    input_file = sys.argv[1]

    if ":" in sys.argv[2]:
        Nmin = int(sys.argv[2].split(":")[0])
        Nmax = int(sys.argv[2].split(":")[1])
        Nstep = int(sys.argv[2].split(":")[2])
    else:
        Nmin = int(sys.argv[2])
        Nmax = Nmin+1
        Nstep = 1
    if ":" in sys.argv[3]:
        kmin = int(sys.argv[3].split(":")[0])
        kmax = int(sys.argv[3].split(":")[1])
        kstep = int(sys.argv[3].split(":")[2])
    else:
        kmin = int(sys.argv[3])
        kmax = kmin+1
        kstep = 1
    output_fname = sys.argv[4]
    if output_fname[-4:] != ".csv":
        print(f"only csv files allowed. {output_fname} given. Stop.")
        exit()


    # now make the whole list of n's and k's
    runlist = []
    for N in range(Nmin, Nmax, Nstep):
        for k in range(kmin, kmax, kstep):
            runlist.append([N,k])

    for el in runlist:
        [N,k] = el
        df = pl.read_csv(input_file, has_header=False, skip_rows=1, columns=[i+1 for i in range(k)], n_rows=N)
        labels = pl.Series("genes", [f"gene_{x}" for x in range(N)])
        df.insert_column(0, labels)
        this_output_fname = output_fname[:-4]+f"_{N}"+f"_{k}"+".csv"
        print(df.head())
        # df.with_columns(pl.col(col).cast(pl.Float64).round(5) for col in df.columns if col != "genes").write_csv(this_output_fname)
        df.with_columns(pl.col(col).round(5) for col in df.columns if col != "genes").write_csv(this_output_fname)
        print(f"{N}x{k} data written to {this_output_fname}")

    time_end = time.perf_counter()
    print(f"elapsed write time: {time_end-time_start}")

