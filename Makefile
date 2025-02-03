all: pearson3

pearson3: pearson.3.3.cpp
	g++ -O2 -o pearson3 pearson.3.3.cpp

clean:
	rm pearson3
