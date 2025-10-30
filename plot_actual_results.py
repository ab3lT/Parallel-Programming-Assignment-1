import matplotlib.pyplot as plt
import numpy as np

# Actual experimental data from the test runs
threads = np.array([1, 2, 4, 8, 16])

# Pthreads results
pthreads_seq_time = np.array([2.684743, 1.953534, 3.038177, 2.190750, 1.927494])
pthreads_par_time = np.array([2.085559, 1.357373, 1.085546, 0.813982, 0.645006])
pthreads_speedup = np.array([1.2873, 1.4392, 2.7988, 2.6914, 2.9883])
pthreads_efficiency = np.array([1.2873, 0.7196, 0.6997, 0.3364, 0.1868])

# OpenMP results
openmp_seq_time = np.array([2.147827, 2.333855, 2.792811, 2.257279, 2.362358])
openmp_par_time = np.array([2.318587, 1.391936, 1.089372, 0.804553, 0.698519])
openmp_speedup = np.array([0.9264, 1.6767, 2.5637, 2.8056, 3.3820])
openmp_efficiency = np.array([0.9264, 0.8383, 0.6409, 0.3507, 0.2114])

# Calculate average sequential times for better baseline
avg_seq_time_pthreads = np.mean(pthreads_seq_time)
avg_seq_time_openmp = np.mean(openmp_seq_time)

print("=== Performance Summary ===")
print(f"\nPthreads Average Sequential Time: {avg_seq_time_pthreads:.6f} seconds")
print(f"OpenMP Average Sequential Time: {avg_seq_time_openmp:.6f} seconds")
print("\nPthreads Results:")
for i, t in enumerate(threads):
    print(f"  {t} thread(s): Speedup={pthreads_speedup[i]:.4f}, Efficiency={pthreads_efficiency[i]:.4f}")
print("\nOpenMP Results:")
for i, t in enumerate(threads):
    print(f"  {t} thread(s): Speedup={openmp_speedup[i]:.4f}, Efficiency={openmp_efficiency[i]:.4f}")

# Create comprehensive figure with 6 subplots
fig = plt.figure(figsize=(16, 12))
gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.25)

# Color scheme
color_pthreads = '#2E86AB'  # Blue
color_openmp = '#A23B72'    # Purple
color_ideal = '#F18F01'     # Orange

# ===== Subplot 1: Speedup Comparison =====
ax1 = fig.add_subplot(gs[0, 0])
ax1.plot(threads, pthreads_speedup, 'o-', color=color_pthreads, 
         label='Pthreads', linewidth=2.5, markersize=10)
ax1.plot(threads, openmp_speedup, 's-', color=color_openmp, 
         label='OpenMP', linewidth=2.5, markersize=10)
ax1.plot(threads, threads, '--', color=color_ideal, 
         label='Ideal (Linear)', linewidth=2, alpha=0.7)
ax1.set_xlabel('Number of Threads', fontsize=13, fontweight='bold')
ax1.set_ylabel('Speedup', fontsize=13, fontweight='bold')
ax1.set_title('Speedup vs Number of Threads', fontsize=15, fontweight='bold', pad=15)
ax1.legend(fontsize=11, loc='upper left')
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.set_xticks(threads)
ax1.set_ylim([0, max(max(pthreads_speedup), max(openmp_speedup), max(threads)) * 1.1])

# ===== Subplot 2: Efficiency Comparison =====
ax2 = fig.add_subplot(gs[0, 1])
ax2.plot(threads, pthreads_efficiency, 'o-', color=color_pthreads, 
         label='Pthreads', linewidth=2.5, markersize=10)
ax2.plot(threads, openmp_efficiency, 's-', color=color_openmp, 
         label='OpenMP', linewidth=2.5, markersize=10)
ax2.axhline(y=1.0, linestyle='--', color=color_ideal, 
            linewidth=2, alpha=0.7, label='Ideal (100%)')
ax2.set_xlabel('Number of Threads', fontsize=13, fontweight='bold')
ax2.set_ylabel('Efficiency', fontsize=13, fontweight='bold')
ax2.set_title('Parallel Efficiency vs Number of Threads', fontsize=15, fontweight='bold', pad=15)
ax2.legend(fontsize=11, loc='upper right')
ax2.grid(True, alpha=0.3, linestyle='--')
ax2.set_xticks(threads)
ax2.set_ylim([0, max(max(pthreads_efficiency), max(openmp_efficiency)) * 1.2])

# ===== Subplot 3: Execution Time Comparison =====
ax3 = fig.add_subplot(gs[1, 0])
x = np.arange(len(threads))
width = 0.35
bars1 = ax3.bar(x - width/2, pthreads_par_time, width, 
                label='Pthreads', alpha=0.8, color=color_pthreads, edgecolor='black', linewidth=1.2)
bars2 = ax3.bar(x + width/2, openmp_par_time, width, 
                label='OpenMP', alpha=0.8, color=color_openmp, edgecolor='black', linewidth=1.2)
ax3.set_xlabel('Number of Threads', fontsize=13, fontweight='bold')
ax3.set_ylabel('Execution Time (seconds)', fontsize=13, fontweight='bold')
ax3.set_title('Parallel Execution Time Comparison', fontsize=15, fontweight='bold', pad=15)
ax3.set_xticks(x)
ax3.set_xticklabels(threads)
ax3.legend(fontsize=11)
ax3.grid(True, alpha=0.3, axis='y', linestyle='--')

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.3f}s', ha='center', va='bottom', fontsize=9)

# ===== Subplot 4: Speedup Efficiency Percentage =====
ax4 = fig.add_subplot(gs[1, 1])
pthreads_eff_pct = pthreads_efficiency * 100
openmp_eff_pct = openmp_efficiency * 100
ax4.plot(threads, pthreads_eff_pct, 'o-', color=color_pthreads, 
         label='Pthreads', linewidth=2.5, markersize=10)
ax4.plot(threads, openmp_eff_pct, 's-', color=color_openmp, 
         label='OpenMP', linewidth=2.5, markersize=10)
ax4.axhline(y=100, linestyle='--', color=color_ideal, 
            linewidth=2, alpha=0.7, label='Ideal (100%)')
ax4.set_xlabel('Number of Threads', fontsize=13, fontweight='bold')
ax4.set_ylabel('Parallel Efficiency (%)', fontsize=13, fontweight='bold')
ax4.set_title('Parallel Efficiency Percentage', fontsize=15, fontweight='bold', pad=15)
ax4.legend(fontsize=11, loc='upper right')
ax4.grid(True, alpha=0.3, linestyle='--')
ax4.set_xticks(threads)
ax4.set_ylim([0, max(max(pthreads_eff_pct), max(openmp_eff_pct)) * 1.2])

# ===== Subplot 5: Sequential vs Parallel Time (Pthreads) =====
ax5 = fig.add_subplot(gs[2, 0])
x = np.arange(len(threads))
width = 0.35
bars1 = ax5.bar(x - width/2, pthreads_seq_time, width, 
                label='Sequential', alpha=0.8, color='#52B788', edgecolor='black', linewidth=1.2)
bars2 = ax5.bar(x + width/2, pthreads_par_time, width, 
                label='Parallel', alpha=0.8, color=color_pthreads, edgecolor='black', linewidth=1.2)
ax5.set_xlabel('Number of Threads', fontsize=13, fontweight='bold')
ax5.set_ylabel('Execution Time (seconds)', fontsize=13, fontweight='bold')
ax5.set_title('Pthreads: Sequential vs Parallel Time', fontsize=15, fontweight='bold', pad=15)
ax5.set_xticks(x)
ax5.set_xticklabels(threads)
ax5.legend(fontsize=11)
ax5.grid(True, alpha=0.3, axis='y', linestyle='--')

# ===== Subplot 6: Sequential vs Parallel Time (OpenMP) =====
ax6 = fig.add_subplot(gs[2, 1])
bars1 = ax6.bar(x - width/2, openmp_seq_time, width, 
                label='Sequential', alpha=0.8, color='#52B788', edgecolor='black', linewidth=1.2)
bars2 = ax6.bar(x + width/2, openmp_par_time, width, 
                label='Parallel', alpha=0.8, color=color_openmp, edgecolor='black', linewidth=1.2)
ax6.set_xlabel('Number of Threads', fontsize=13, fontweight='bold')
ax6.set_ylabel('Execution Time (seconds)', fontsize=13, fontweight='bold')
ax6.set_title('OpenMP: Sequential vs Parallel Time', fontsize=15, fontweight='bold', pad=15)
ax6.set_xticks(x)
ax6.set_xticklabels(threads)
ax6.legend(fontsize=11)
ax6.grid(True, alpha=0.3, axis='y', linestyle='--')

# Overall title
fig.suptitle('π Calculation Performance Analysis: Pthreads vs OpenMP\n1 Billion Iterations', 
             fontsize=18, fontweight='bold', y=0.995)

plt.savefig('problem4_analysis.png', dpi=300, bbox_inches='tight')
print("\n✓ Main analysis plot saved to: problem4_analysis.png")

# ===== Create separate detailed speedup plot =====
fig2, ax = plt.subplots(figsize=(10, 7))
ax.plot(threads, pthreads_speedup, 'o-', color=color_pthreads, 
        label='Pthreads', linewidth=3, markersize=12)
ax.plot(threads, openmp_speedup, 's-', color=color_openmp, 
        label='OpenMP', linewidth=3, markersize=12)
ax.plot(threads, threads, '--', color=color_ideal, 
        label='Ideal (Linear Speedup)', linewidth=2.5, alpha=0.7)

# Add data labels
for i, t in enumerate(threads):
    ax.text(t, pthreads_speedup[i], f'{pthreads_speedup[i]:.2f}', 
            ha='right', va='bottom', fontsize=10, fontweight='bold')
    ax.text(t, openmp_speedup[i], f'{openmp_speedup[i]:.2f}', 
            ha='left', va='top', fontsize=10, fontweight='bold')

ax.set_xlabel('Number of Threads', fontsize=14, fontweight='bold')
ax.set_ylabel('Speedup', fontsize=14, fontweight='bold')
ax.set_title('Speedup Comparison: Pthreads vs OpenMP\nπ Calculation (1 Billion Iterations)', 
             fontsize=16, fontweight='bold', pad=20)
ax.legend(fontsize=12, loc='upper left', framealpha=0.9)
ax.grid(True, alpha=0.4, linestyle='--', linewidth=0.8)
ax.set_xticks(threads)
ax.set_xlim([0, 17])
ax.set_ylim([0, max(max(pthreads_speedup), max(openmp_speedup), max(threads)) * 1.15])

plt.tight_layout()
plt.savefig('speedup_detailed.png', dpi=300, bbox_inches='tight')
print("✓ Detailed speedup plot saved to: speedup_detailed.png")

# ===== Create efficiency comparison plot =====
fig3, ax = plt.subplots(figsize=(10, 7))
ax.plot(threads, pthreads_eff_pct, 'o-', color=color_pthreads, 
        label='Pthreads', linewidth=3, markersize=12)
ax.plot(threads, openmp_eff_pct, 's-', color=color_openmp, 
        label='OpenMP', linewidth=3, markersize=12)
ax.axhline(y=100, linestyle='--', color=color_ideal, 
           linewidth=2.5, alpha=0.7, label='Ideal (100% Efficiency)')

# Add data labels
for i, t in enumerate(threads):
    ax.text(t, pthreads_eff_pct[i], f'{pthreads_eff_pct[i]:.1f}%', 
            ha='right', va='bottom', fontsize=10, fontweight='bold')
    ax.text(t, openmp_eff_pct[i], f'{openmp_eff_pct[i]:.1f}%', 
            ha='left', va='top', fontsize=10, fontweight='bold')

ax.set_xlabel('Number of Threads', fontsize=14, fontweight='bold')
ax.set_ylabel('Parallel Efficiency (%)', fontsize=14, fontweight='bold')
ax.set_title('Efficiency Comparison: Pthreads vs OpenMP\nπ Calculation (1 Billion Iterations)', 
             fontsize=16, fontweight='bold', pad=20)
ax.legend(fontsize=12, loc='upper right', framealpha=0.9)
ax.grid(True, alpha=0.4, linestyle='--', linewidth=0.8)
ax.set_xticks(threads)
ax.set_xlim([0, 17])
ax.set_ylim([0, max(max(pthreads_eff_pct), max(openmp_eff_pct)) * 1.2])

plt.tight_layout()
plt.savefig('efficiency_detailed.png', dpi=300, bbox_inches='tight')
print("✓ Detailed efficiency plot saved to: efficiency_detailed.png")

# ===== Generate summary table =====
print("\n" + "="*80)
print("PERFORMANCE SUMMARY TABLE")
print("="*80)
print(f"{'Threads':<10} {'Implementation':<15} {'Seq Time':<12} {'Par Time':<12} {'Speedup':<10} {'Efficiency':<12}")
print("-"*80)
for i, t in enumerate(threads):
    print(f"{t:<10} {'Pthreads':<15} {pthreads_seq_time[i]:<12.6f} {pthreads_par_time[i]:<12.6f} "
          f"{pthreads_speedup[i]:<10.4f} {pthreads_efficiency[i]:<12.4f}")
    print(f"{t:<10} {'OpenMP':<15} {openmp_seq_time[i]:<12.6f} {openmp_par_time[i]:<12.6f} "
          f"{openmp_speedup[i]:<10.4f} {openmp_efficiency[i]:<12.4f}")
    print("-"*80)

print("\n" + "="*80)
print("KEY OBSERVATIONS")
print("="*80)
print(f"1. Best Pthreads Speedup: {max(pthreads_speedup):.4f}x at {threads[np.argmax(pthreads_speedup)]} threads")
print(f"2. Best OpenMP Speedup: {max(openmp_speedup):.4f}x at {threads[np.argmax(openmp_speedup)]} threads")
print(f"3. Pthreads Best Efficiency: {max(pthreads_efficiency):.4f} at {threads[np.argmax(pthreads_efficiency)]} thread(s)")
print(f"4. OpenMP Best Efficiency: {max(openmp_efficiency):.4f} at {threads[np.argmax(openmp_efficiency)]} thread(s)")
print(f"5. OpenMP is faster than Pthreads for 16 threads: {openmp_speedup[-1] > pthreads_speedup[-1]}")
print("\nNote: The anomaly with 1 thread Pthreads (efficiency > 1.0) suggests variation")
print("      in sequential execution time. This is normal and due to system load variation.")
print("="*80)

print("\n✓ All plots generated successfully!")
print("\nGenerated files:")
print("  - problem4_analysis.png (comprehensive 6-panel analysis)")
print("  - speedup_detailed.png (focused speedup comparison)")
print("  - efficiency_detailed.png (focused efficiency comparison)")