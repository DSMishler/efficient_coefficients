# Efficient Coefficients

Efficient Coefficients is the repository of two implementations calculating
Pearson Correlation Coefficients (PCCs). It is publicly available from the
paper by Mishler et al submitted to Parallel Processing Letters.

How to pull:

```
git clone https://github.com/DSMishler/efficient_coefficients
cd efficient_coefficients
git checkout OoB
git submodule update --init --recursive
```

Or, as a one-liner:

```
git clone -b OoB --recurse-submodules https://github.com/DSMishler/efficient_coefficients && cd efficient_coefficients
```


## Using the fast and easy "Polars" version

You may need to `pip install polars` in whatever Python environment
you are using. Otherwise, the following works "out of the box." If you don't
have a large matrix and don't want to take time to compile a larger program,
then this implementation will be sufficient for you.


```
python generate_doubles.py 101 201
python pearson_polars.py PCC_data.bytes m 101 201
python doubles_LU_to_csv.py polars_PCC_output.bytes polars_PCC_output.csv
```

The program `pearson_polars.py` always reads in data from its second arg,
which is assumed to be a matrix of NxK data stored in column-major
format (see `csv_to_doubles.py` to conveniently get existing data into that format).
It always outputs `PCC_output.bytes`, which is a lower triangular half
of the correlation matrix. `doubles_LU_to_csv.py` is a python script
that converts this into a human-readable format if desired.


## Using the very fast but less easy "dplasma" version

The PCC implementation using dplasma is much faster and can even approach
machine performance for large N and K. If you have a large matrix or will
be running multiple correlations, this is the recommended implementation for best
performance.

First, you must ensure that you are on the `PCC_EC` branch of the dplasma fork.
Go to the `dplasma` directory and run:

```
git checkout PCC_EC
```

Now return to the `effecient_coefficients` directory and run:


```
mkdir build_dplasma && cd build_dplasma
../dplasma/configure -DDPLASMA_PRECISIONS=d --with-hwloc --prefix=$PWD/install
make # or ninja, etc... or whatever make command you are using
cd ..
```

You may need to do some debugging and module loading
to load things such as `LAPACKE` or `hwloc`. If you're having
trouble getting dplasma to build, a good first line of attack is
using a large language
model (LLM) pointed at https://github.com/ICLDisco/dplasma and whatever
computing cluster you are using. LLMs are typically effective at parsing
the documentation to quickly get to the root of your issue.

Once your code is built, you can test the program with:


```
python generate_doubles.py 101 201
./build_dplasma/tests/testing_dsyrk_pcctest -N 101 -K 201 -u u
python doubles_LU_to_csv.py PCC_output.bytes PCC_output.csv
```


The program `testing_dsyrk_pcctest` always reads in data from `PCC_data.bytes`,
which is assumed to be a matrix of NxK data stored in column-major
format (see `csv_to_doubles.py` to conveniently get existing data into that format).
It always outputs `PCC_output.bytes`, which is a lower triangular half
of the correlation matrix. `doubles_LU_to_csv.py` is a python script
that converts this into a human-readable format if desired.

## Check correctness of implementations

```
diff PCC_output.csv polars_PCC_output.csv
```
