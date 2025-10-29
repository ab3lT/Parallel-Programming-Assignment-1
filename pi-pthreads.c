#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <sys/time.h>

double sum = 0.0;
pthread_mutex_t sum_mutex = PTHREAD_MUTEX_INITIALIZER;
long iterations;
int num_threads;

typedef struct
{
    int thread_id;
} thread_data_t;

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

void *calculatePartialSum(void *arg)
{
    thread_data_t *data = (thread_data_t *)arg;
    int thread_id = data->thread_id;
    double local_sum = 0.0;
    double factor = 1.0;

    // Each thread works on its portion of iterations
    for (long k = thread_id; k < iterations; k += num_threads)
    {
        // Determine the sign based on position
        factor = (k % 2 == 0) ? 1.0 : -1.0;
        local_sum += factor / (2 * k + 1);
    }

    // Critical section: add to global sum
    pthread_mutex_lock(&sum_mutex);
    sum += local_sum;
    pthread_mutex_unlock(&sum_mutex);

    pthread_exit(NULL);
}

double sequentialCompute(long iters)
{
    double factor = 1.0;
    double seq_sum = 0.0;

    for (long k = 0; k < iters; k++)
    {
        seq_sum += factor / (2 * k + 1);
        factor = -factor;
    }

    return 4.0 * seq_sum;
}

double parallelCompute(long iters, int threads)
{
    pthread_t *thread_handles;
    thread_data_t *thread_data;

    iterations = iters;
    num_threads = threads;
    sum = 0.0;

    thread_handles = malloc(threads * sizeof(pthread_t));
    thread_data = malloc(threads * sizeof(thread_data_t));

    // Create threads
    for (int i = 0; i < threads; i++)
    {
        thread_data[i].thread_id = i;
        pthread_create(&thread_handles[i], NULL, calculatePartialSum,
                       (void *)&thread_data[i]);
    }

    // Join threads
    for (int i = 0; i < threads; i++)
    {
        pthread_join(thread_handles[i], NULL);
    }

    free(thread_handles);
    free(thread_data);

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
    long iters;
    int threads;

    if (argc < 3)
    {
        printf("\nUsage: %s <iterations> <num_threads>\n", argv[0]);
        printf("Example: %s 1000000000 4\n", argv[0]);
        return 1;
    }

    iters = strtol(argv[1], NULL, 10);
    threads = strtol(argv[2], NULL, 10);

    printf("\n=== Pi Calculation with Pthreads ===\n");
    printf("Iterations: %ld, Threads: %d\n\n", iters, threads);

    // Time sequential calculation
    sequentialStart = getTime();
    sequentialPi = sequentialCompute(iters);
    sequentialEnd = getTime();
    sequentialTime = sequentialEnd - sequentialStart;

    // Time parallel calculation
    parallelStart = getTime();
    parallelPi = parallelCompute(iters, threads);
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
    double efficiency = speedup / threads;

    printf("Sequential Time: %.6f seconds\n", sequentialTime);
    printf("Parallel Time: %.6f seconds\n", parallelTime);
    printf("Speedup: %.4f\n", speedup);
    printf("Efficiency: %.4f\n\n", efficiency);

    return 0;
}