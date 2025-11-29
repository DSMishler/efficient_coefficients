import os


nmin = 5000
nmax = 5001
nstep = 1
kmin = 10
kmax = 51
kstep = 10
smin = 0
smax = 21
sstep = 1
datasets = [f"noised_{n}_{k}_{s}" for n in range(nmin, nmax, nstep) for k in range(kmin, kmax, kstep) for s in range(smin, smax, sstep)]

zip_files_cmd = "zip pccrand_data/pccrand.zip"

os.system(f"python generate_noised.py {nmin}:{nmax}:{nstep} {kmin}:{kmax}:{kstep} {smin}:{smax}:{sstep} synthetic_data/noised.csv")
os.system("mkdir pccrand_data")
for dataset in datasets:
    print(f"processing {dataset}")
    os.system(f"./omp_parallel_pearson3 synthetic_data/{dataset}.csv -h > pccrand_data/{dataset}_hist.csv")
    zip_files_cmd += f" pccrand_data/{dataset}_hist.csv"


os.system(zip_files_cmd)
