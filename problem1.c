/* problem1.c
   Computes T_serial = n^2 (microseconds)
            T_parallel = n^2/p + log2(p)
   For n = 10,20,40,...,320 and p = 1,2,4,...,128
   Prints CSV to stdout (redirect to file).
*/
#include <stdio.h>
#include <math.h>

int main(void)
{
    int n_values[] = {10, 20, 40, 80, 160, 320};
    int p_values[] = {1, 2, 4, 8, 16, 32, 64, 128};

    printf("n,p,T_serial_us,T_parallel_us,speedup,efficiency\n");

    for (int ni = 0; ni < sizeof(n_values) / sizeof(n_values[0]); ++ni)
    {
        int n = n_values[ni];
        double t_serial = (double)n * (double)n; // microseconds
        for (int pi = 0; pi < sizeof(p_values) / sizeof(p_values[0]); ++pi)
        {
            int p = p_values[pi];
            double t_parallel = t_serial / (double)p + (log((double)p) / log(2.0));
            double speedup = t_serial / t_parallel;
            double efficiency = speedup / (double)p;
            printf("%d,%d,%.6f,%.6f,%.6f,%.6f\n",
                   n, p, t_serial, t_parallel, speedup, efficiency);
        }
    }
    return 0;
}
