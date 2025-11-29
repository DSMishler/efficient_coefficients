all: pearson3 parallel_pearson3 omp_parallel_pearson3

pearson3: pearson.3.3.cpp
	g++ -O2 -o pearson3 pearson.3.3.cpp

parallel_pearson3: parallel_pearson.3.3.cpp
	g++ -O2 -o parallel_pearson3 parallel_pearson.3.3.cpp

omp_parallel_pearson3: omp_parallel_pearson.3.3.cpp
	g++ -O2 -fopenmp -o omp_parallel_pearson3 omp_parallel_pearson.3.3.cpp

clean:
	rm pearson3 parallel_pearson3
