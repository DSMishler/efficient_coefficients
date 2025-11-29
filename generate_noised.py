import polars as pl
import numpy as np
import sys


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print(f"usage: generate_noised.py <N> <k> <gamma> <output_fname>")
        print("<N> can be in the form of <min:max:step> (non-inclusive max)")
        print("<k> can be in the form of <min:max:step> (non-inclusive max)")
        print("<sigma> can be in the form of <min:max:step> (non-inclusive max)")
        exit()

    if ":" in sys.argv[1]:
        Nmin = int(sys.argv[1].split(":")[0])
        Nmax = int(sys.argv[1].split(":")[1])
        Nstep = int(sys.argv[1].split(":")[2])
    else:
        Nmin = int(sys.argv[1])
        Nmax = Nmin+1
        Nstep = 1
    if ":" in sys.argv[2]:
        kmin = int(sys.argv[2].split(":")[0])
        kmax = int(sys.argv[2].split(":")[1])
        kstep = int(sys.argv[2].split(":")[2])
    else:
        kmin = int(sys.argv[2])
        kmax = kmin+1
        kstep = 1
    if ":" in sys.argv[3]:
        smin = int(sys.argv[3].split(":")[0])
        smax = int(sys.argv[3].split(":")[1])
        sstep = int(sys.argv[3].split(":")[2])
    else:
        smin = int(sys.argv[3])
        smax = smin+1
        sstep = 1
    output_fname = sys.argv[4]
    if output_fname[-4:] != ".csv":
        print(f"only csv files allowed. {output_fname} given. Stop.")
        exit()

    # now make the whole list of n's and k's
    runlist = []
    for N in range(Nmin, Nmax, Nstep):
        for k in range(kmin, kmax, kstep):
            for s in range(smin, smax, sstep):
                runlist.append([N,k,s])

    for el in runlist:
        [N,k,s] = el
        dataset_scale=10
        dataset_A = np.random.normal(loc=50, scale=10, size=k)
        data = np.array([dataset_A for n in range(N)])
        for n in range(N):
            data[n] += np.random.normal(loc=0, scale=s, size=k)
        # print(data)
        df = pl.DataFrame(
            data,
            # index=[f"gene_{x}" for x in range(N)],
            schema=[f"sample_{x}" for x in range(k)])
        labels = pl.Series("genes", [f"gene_{x}" for x in range(N)])
        df.insert_column(0, labels)

        this_output_fname = output_fname[:-4]+f"_{N}"+f"_{k}"+f"_{s}"+".csv"
        df.with_columns(pl.col(col).round(5) for col in df.columns if col != "genes").write_csv(this_output_fname)
        print(f"{N}x{k} data written to {this_output_fname}")

    # df.to_csv(output_fname)
    # print(f"{N}x{k} data written to {output_fname}")
