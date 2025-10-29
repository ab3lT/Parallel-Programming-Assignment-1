#include <stdio.h>
#include <stdlib.h>
#include <math.h>

double calculate_speedup(int n, int p)
{
    double T_serial = n * n;
    double T_parallel = (n * n) / (double)p + log2(p);
    return T_serial / T_parallel;
}

double calculate_efficiency(double speedup, int p)
{
    return speedup / p;
}

int main()
{
    FILE *fp;
    int n_values[] = {10, 20, 40, 80, 160, 320};
    int p_values[] = {1, 2, 4, 8, 16, 32, 64, 128};
    int n_count = 6;
    int p_count = 8;

    // Create output file for results
    fp = fopen("problem1_results.txt", "w");
    if (fp == NULL)
    {
        printf("Error opening file!\n");
        return 1;
    }

    fprintf(fp, "n,p,T_serial,T_parallel,Speedup,Efficiency\n");

    printf("\n=== Problem 1: Speedup and Efficiency Analysis ===\n\n");

    for (int i = 0; i < n_count; i++)
    {
        int n = n_values[i];
        printf("Results for n = %d:\n", n);
        printf("p\tT_serial\tT_parallel\tSpeedup\t\tEfficiency\n");
        printf("-----------------------------------------------------------\n");

        for (int j = 0; j < p_count; j++)
        {
            int p = p_values[j];
            double T_serial = n * n;
            double T_parallel = (n * n) / (double)p + log2(p);
            double speedup = calculate_speedup(n, p);
            double efficiency = calculate_efficiency(speedup, p);

            printf("%d\t%.2f\t\t%.2f\t\t%.4f\t\t%.4f\n",
                   p, T_serial, T_parallel, speedup, efficiency);

            fprintf(fp, "%d,%d,%.2f,%.2f,%.4f,%.4f\n",
                    n, p, T_serial, T_parallel, speedup, efficiency);
        }
        printf("\n");
    }

    fclose(fp);

    printf("\n=== Analysis ===\n");
    printf("Results saved to problem1_results.txt\n\n");

    printf("Observations:\n");
    printf("1. As p increases with n fixed:\n");
    printf("   - Speedup increases initially but saturates due to log2(p) overhead\n");
    printf("   - Efficiency decreases as overhead becomes more significant\n\n");

    printf("2. As n increases with p fixed:\n");
    printf("   - Speedup improves (overhead becomes less significant)\n");
    printf("   - Efficiency increases as the problem size dominates overhead\n\n");

    return 0;
}