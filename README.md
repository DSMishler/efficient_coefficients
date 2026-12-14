# Efficient Coefficients

Working directory for Daniel Mishler

```
git clone https://github.com/DSMishler/efficient_coefficients
git checkout OoB
git submodule update --init --recursive
```

Or, as a one-liner:

```
git clone -b OoB --recurse-submodules https://github.com/DSMishler/efficient_coeffients
```


## Using the fast and easy "Polars" version

You may need to `pip install polars` in whatever Python environment
you are using.


```
python generate_doubles.py 101 201
python pearson_polars.py PCC_data.bytes m 101 201
python doubles_LU_to_csv.py polars_PCC_output.bytes polars_PCC_output.csv
```

The program `pearson_polars.py` always reads in data from its second arg,
which is assumed to be an arranged matrix of NxK data stored in column-major
format (see `csv_to_doubles.py` to conveniently get this data into that format).
It always outputs `PCC_output.bytes`, which is a lower triangular half
of the correlation matrix. `doubles_LU_to_csv.py` is a python script
that converts this into a human-readable format if desired.


## Using the very fast but less easy "dplasma" version

```
mkdir build_dplasma && cd build_dplasma
../dplasma/configure -DDPLASMA_PRECISIONS=d --with-hwloc --prefix=$PWD/install
cd ..
```

You may need to do some debugging and module loading
to load things such as LAPACKE or HWLOC. I recommend using a large language
model pointed at https://github.com/ICLDisco/dplasma and whatever
computing cluster you are using. They are typically quite good at parsing
the documentation to quickly get to the root of your issue.


```
python generate_doubles.py 101 201
./build_dplasma/tests/testing_dsyrk_pcctest -N 101 -K 201 -u u
python doubles_LU_to_csv.py PCC_output.bytes PCC_output.csv
```


The program `testing_dsyrk_pcctest` always reads in data from `PCC_data.bytes`,
which is assumed to be an arranged matrix of NxK data stored in column-major
format (see `csv_to_doubles.py` to conveniently get this data into that format).
It always outputs `PCC_output.bytes`, which is a lower triangular half
of the correlation matrix. `doubles_LU_to_csv.py` is a python script
that converts this into a human-readable format if desired.

## Check correctness of implementations

```
diff PCC_output.csv polars_PCC_output.csv
```
