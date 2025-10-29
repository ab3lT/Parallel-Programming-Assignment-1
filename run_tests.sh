#!/bin/bash

# Performance Testing Script for Problem 4

echo "=== Compiling Programs ==="
echo "Compiling Pthreads version..."
gcc -o pi-pthreads pi-pthreads.c -lpthread -lm -O3

echo "Compiling OpenMP version..."
gcc -o pi-openmp pi-openmp.c -fopenmp -lm -O3

echo "Compiling Problem 1..."
gcc -o problem1 problem1.c -lm -O3

echo ""
echo "=== Running Problem 1 ==="
./problem1

# Set iterations for at least 5 seconds runtime
ITERATIONS=1000000000

echo ""
echo "=== Testing Pthreads Implementation ==="
echo "Iterations: $ITERATIONS"
echo ""

for threads in 1 2 4 8 16
do
    echo "Running with $threads thread(s)..."
    ./pi-pthreads $ITERATIONS $threads
    echo "----------------------------------------"
done

echo ""
echo "=== Testing OpenMP Implementation ==="
echo "Iterations: $ITERATIONS"
echo ""

for threads in 1 2 4 8 16
do
    echo "Running with $threads thread(s)..."
    ./pi-openmp $ITERATIONS $threads
    echo "----------------------------------------"
done

echo ""
echo "=== Performance Data Collection Complete ==="
echo "Results saved for analysis and plotting"