import pandas as pd
import numpy as np
import sys

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(f"usage: generate_synthetic.py <N> <k> <output_fname>")
        print("<N> can be in the form of <min:max:step> (non-inclusive max)")
    else:
        if ":" in sys.argv[1]:
            Nmin = int(sys.argv[1].split(":")[0])
            Nmax = int(sys.argv[1].split(":")[1])
            Nstep = int(sys.argv[1].split(":")[2])
        else:
            Nmin = int(sys.argv[1])
            Nmax = Nmin+1
            Nstep = 1
        k = int(sys.argv[2])
        output_fname = sys.argv[3]
        if output_fname[-4:] != ".csv":
            print(f"only csv files allowed. {output_fname} given. Stop.")
            exit()

        for N in range(Nmin, Nmax, Nstep):
            pass
        # Now "N" contains the maximum it ever will be (which is different
        # from Nmax)
        data = np.random.normal(size=[N,k])
        df = pd.DataFrame(
            data,
            index=[f"gene_{x}" for x in range(N)],
            columns=[f"sample_{x}" for x in range(k)])

        for N in range(Nmin, Nmax, Nstep):
            this_output_fname = output_fname[:-4]+f"_{N}"+".csv"
            df.head(N).to_csv(this_output_fname)
            print(f"{N}x{k} data written to {this_output_fname}")

        # df.to_csv(output_fname)
        # print(f"{N}x{k} data written to {output_fname}")
