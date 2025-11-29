import os


datasets = [
    "GDS1439_prostate_cancer_progression",
    "GDS2504_fly_reproduction",
    "GDS4953_rat_liver_low_cobalt",
    "GDS4954_rat_liver_high_cobalt",
    "GDS5262_mycophenolic_acid_cancer"]

zip_files_cmd = "zip proteomics_data/proteomics.zip"

for dataset in datasets:
    print(f"processing {dataset}")
    os.system(f"./omp_parallel_pearson3 proteomics_data/{dataset}.csv -h > proteomics_data/{dataset}_hist.csv")
    zip_files_cmd += f" proteomics_data/{dataset}_hist.csv"


os.system(zip_files_cmd)
