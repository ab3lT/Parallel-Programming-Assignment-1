#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
#include <sys/time.h>

double getTime()
{
    const double kMicro = 1.0e-6;
    struct timeval TV;
    const int RC = gettimeofday(&TV, NULL);
    if (RC == -1)
    {
        printf("ERROR: Bad call to gettimeofday\n");
        return (-1);
    }
    return (((double)TV.tv_sec) + kMicro * ((double)TV.tv_usec));
}

double sequentialCompute(long iterations)
{
    double factor = 1.0;
    double sum = 0.0;

    for (long k = 0; k < iterations; k++)
    {
        sum += factor / (2 * k + 1);
        factor = -factor;
    }

    return 4.0 * sum;
}

double parallelCompute(long iterations, int numberOfThreads)
{
    double sum = 0.0;
    double factor;

    omp_set_num_threads(numberOfThreads);

#pragma omp parallel for reduction(+ : sum) private(factor)
    for (long k = 0; k < iterations; k++)
    {
        factor = (k % 2 == 0) ? 1.0 : -1.0;
        sum += factor / (2 * k + 1);
    }

    return 4.0 * sum;
}

double getDifference(double calculatedPi)
{
    return calculatedPi - 3.14159265358979323846;
}

int main(int argc, char *argv[])
{
    double sequentialStart, sequentialEnd, sequentialTime;
    double parallelStart, parallelEnd, parallelTime;
    double sequentialPi, parallelPi;
    double sequentialDifference, parallelDifference;
    long iterations;
    int numberOfThreads;

    if (argc < 3)
    {
        printf("\nUsage: %s <iterations> <num_threads>\n", argv[0]);
        printf("Example: %s 1000000000 4\n", argv[0]);
        return 1;
    }

    iterations = strtol(argv[1], NULL, 10);
    numberOfThreads = strtol(argv[2], NULL, 10);

    printf("\n=== Pi Calculation with OpenMP ===\n");
    printf("Iterations: %ld, Threads: %d\n\n", iterations, numberOfThreads);

    // Time sequential calculation
    sequentialStart = getTime();
    sequentialPi = sequentialCompute(iterations);
    sequentialEnd = getTime();
    sequentialTime = sequentialEnd - sequentialStart;

    // Time parallel calculation
    parallelStart = getTime();
    parallelPi = parallelCompute(iterations, numberOfThreads);
    parallelEnd = getTime();
    parallelTime = parallelEnd - parallelStart;

    // Calculate differences
    sequentialDifference = getDifference(sequentialPi);
    parallelDifference = getDifference(parallelPi);

    // Print results
    printf("Sequential Calculation: %.15f\n", sequentialPi);
    printf("Difference from PI: %.15f\n\n", sequentialDifference);
    printf("Parallel Calculation: %.15f\n", parallelPi);
    printf("Difference from PI: %.15f\n\n", parallelDifference);

    // Validate parallel computation
    double difference = parallelDifference - sequentialDifference;
    if (difference < .01 && difference > -.01)
        printf("Parallel calculation is VALID!\n\n");
    else
        printf("Parallel calculation is INVALID!\n\n");

    // Calculate speedup and efficiency
    double speedup = sequentialTime / parallelTime;
    double efficiency = speedup / numberOfThreads;

    printf("Sequential Time: %.6f seconds\n", sequentialTime);
    printf("Parallel Time: %.6f seconds\n", parallelTime);
    printf("Speedup: %.4f\n", speedup);
    printf("Efficiency: %.4f\n\n", efficiency);

    return 0;
}