import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Read Problem 1 results
def plot_problem1():
    df = pd.read_csv('problem1_results.txt')
    
    # Plot 1: Speedup vs Number of Processors for different n
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    n_values = [10, 20, 40, 80, 160, 320]
    colors = plt.cm.viridis(np.linspace(0, 1, len(n_values)))
    
    # Speedup vs p
    ax1 = axes[0, 0]
    for i, n in enumerate(n_values):
        data = df[df['n'] == n]
        ax1.plot(data['p'], data['Speedup'], 'o-', label=f'n={n}', color=colors[i])
    ax1.set_xlabel('Number of Processors (p)', fontsize=12)
    ax1.set_ylabel('Speedup', fontsize=12)
    ax1.set_title('Speedup vs Number of Processors', fontsize=14, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_xscale('log', base=2)
    
    # Efficiency vs p
    ax2 = axes[0, 1]
    for i, n in enumerate(n_values):
        data = df[df['n'] == n]
        ax2.plot(data['p'], data['Efficiency'], 'o-', label=f'n={n}', color=colors[i])
    ax2.set_xlabel('Number of Processors (p)', fontsize=12)
    ax2.set_ylabel('Efficiency', fontsize=12)
    ax2.set_title('Efficiency vs Number of Processors', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xscale('log', base=2)
    
    # Speedup vs n for fixed p
    ax3 = axes[1, 0]
    p_values = [1, 2, 4, 8, 16, 32, 64, 128]
    colors_p = plt.cm.plasma(np.linspace(0, 1, len(p_values)))
    for i, p in enumerate(p_values):
        data = df[df['p'] == p]
        ax3.plot(data['n'], data['Speedup'], 'o-', label=f'p={p}', color=colors_p[i])
    ax3.set_xlabel('Problem Size (n)', fontsize=12)
    ax3.set_ylabel('Speedup', fontsize=12)
    ax3.set_title('Speedup vs Problem Size', fontsize=14, fontweight='bold')
    ax3.legend(ncol=2)
    ax3.grid(True, alpha=0.3)
    
    # Efficiency vs n for fixed p
    ax4 = axes[1, 1]
    for i, p in enumerate(p_values):
        data = df[df['p'] == p]
        ax4.plot(data['n'], data['Efficiency'], 'o-', label=f'p={p}', color=colors_p[i])
    ax4.set_xlabel('Problem Size (n)', fontsize=12)
    ax4.set_ylabel('Efficiency', fontsize=12)
    ax4.set_title('Efficiency vs Problem Size', fontsize=14, fontweight='bold')
    ax4.legend(ncol=2)
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('problem1_analysis.png', dpi=300, bbox_inches='tight')
    print("Problem 1 plots saved to problem1_analysis.png")

# Plot Problem 4 results (manually enter your data)
def plot_problem4():
    # Example data - replace with your actual measurements
    threads = np.array([1, 2, 4, 8, 16])
    
    # Pthreads results (example data - replace with actual)
    pthreads_time = np.array([10.0, 5.2, 2.7, 1.5, 1.0])
    pthreads_speedup = pthreads_time[0] / pthreads_time
    pthreads_efficiency = pthreads_speedup / threads
    
    # OpenMP results (example data - replace with actual)
    openmp_time = np.array([10.0, 5.1, 2.6, 1.4, 0.95])
    openmp_speedup = openmp_time[0] / openmp_time
    openmp_efficiency = openmp_speedup / threads
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Speedup comparison
    ax1 = axes[0, 0]
    ax1.plot(threads, pthreads_speedup, 'o-', label='Pthreads', linewidth=2, markersize=8)
    ax1.plot(threads, openmp_speedup, 's-', label='OpenMP', linewidth=2, markersize=8)
    ax1.plot(threads, threads, '--', label='Ideal (Linear)', alpha=0.5, color='gray')
    ax1.set_xlabel('Number of Threads', fontsize=12)
    ax1.set_ylabel('Speedup', fontsize=12)
    ax1.set_title('Speedup vs Number of Threads', fontsize=14, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Efficiency comparison
    ax2 = axes[0, 1]
    ax2.plot(threads, pthreads_efficiency, 'o-', label='Pthreads', linewidth=2, markersize=8)
    ax2.plot(threads, openmp_efficiency, 's-', label='OpenMP', linewidth=2, markersize=8)
    ax2.axhline(y=1.0, linestyle='--', color='gray', alpha=0.5, label='Ideal')
    ax2.set_xlabel('Number of Threads', fontsize=12)
    ax2.set_ylabel('Efficiency', fontsize=12)
    ax2.set_title('Efficiency vs Number of Threads', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Execution time comparison
    ax3 = axes[1, 0]
    x = np.arange(len(threads))
    width = 0.35
    ax3.bar(x - width/2, pthreads_time, width, label='Pthreads', alpha=0.8)
    ax3.bar(x + width/2, openmp_time, width, label='OpenMP', alpha=0.8)
    ax3.set_xlabel('Number of Threads', fontsize=12)
    ax3.set_ylabel('Execution Time (seconds)', fontsize=12)
    ax3.set_title('Execution Time Comparison', fontsize=14, fontweight='bold')
    ax3.set_xticks(x)
    ax3.set_xticklabels(threads)
    ax3.legend()
    ax3.grid(True, alpha=0.3, axis='y')
    
    # Scalability comparison
    ax4 = axes[1, 1]
    ax4.plot(threads, pthreads_speedup/threads * 100, 'o-', label='Pthreads', linewidth=2, markersize=8)
    ax4.plot(threads, openmp_speedup/threads * 100, 's-', label='OpenMP', linewidth=2, markersize=8)
    ax4.axhline(y=100, linestyle='--', color='gray', alpha=0.5, label='Ideal (100%)')
    ax4.set_xlabel('Number of Threads', fontsize=12)
    ax4.set_ylabel('Parallel Efficiency (%)', fontsize=12)
    ax4.set_title('Parallel Efficiency Percentage', fontsize=14, fontweight='bold')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('problem4_analysis.png', dpi=300, bbox_inches='tight')
    print("Problem 4 plots saved to problem4_analysis.png")

if __name__ == "__main__":
    print("Generating plots...")
    plot_problem1()
    # plot_problem4()
    print("All plots generated successfully!")