import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# -------------------------------------------------------------------------
# 1. SETUP & SIMULATED DATA GENERATION
# -------------------------------------------------------------------------
# Set random seed for perfectly reproducible results
np.random.seed(42)

# Number of strides collected (e.g., from a short treadmill trial run)
n_strides = 20

# Simulate an asymmetric runner:
# Left leg: primarily a high-angle rearfoot striker (mean = 11.0°)
left_fsa = np.random.normal(loc=11.0, scale=3.5, size=n_strides)
# Right leg: primarily a low-angle midfoot striker (mean = 4.5°)
right_fsa = np.random.normal(loc=4.5, scale=4.0, size=n_strides)

# -------------------------------------------------------------------------
# 2. STATISTICAL CALCULATIONS (MEANS & 95% CONFIDENCE INTERVALS)
# -------------------------------------------------------------------------
# Calculate the sample mean for each limb
mean_l = np.mean(left_fsa)
mean_r = np.mean(right_fsa)

# Calculate Standard Error of the Mean (SEM = SD / sqrt(n))
sem_l = stats.sem(left_fsa)
sem_r = stats.sem(right_fsa)

# Compute the critical t-value for a 95% two-tailed confidence interval
# Degrees of freedom (df) = n - 1
confidence_level = 0.95
df = n_strides - 1
t_crit = stats.t.ppf((1 + confidence_level) / 2.0, df)

# Calculate the actual 95% CI margins
ci95_l = sem_l * t_crit
ci95_r = sem_r * t_crit

# -------------------------------------------------------------------------
# 3. PLOT INITIALIZATION & LAYOUT
# -------------------------------------------------------------------------
# Use plt.subplots() instead of plt.figure() to adhere to strict layout standards
fig, ax = plt.subplots(figsize=(7, 8))

# Define clean X-axis coordinates for Left and Right markers
x_left = 0
x_right = 1

# Bound the axes logically to accommodate your target range (-25° to 25°)
y_min, y_max = -25, 25
ax.set_ylim(y_min, y_max)
ax.set_xlim(-0.4, 1.4)

# -------------------------------------------------------------------------
# 4. OVERLAY CLASSIFICATION BOUNDARY BANDS (THE BINS)
# -------------------------------------------------------------------------
# Rearfoot Zone: > 8 degrees (shaded top zone)
ax.axhspan(8, y_max, color='#fee8c8', alpha=0.5, label='Rearfoot (> 8°)')

# Midfoot Zone: 1.6 to 8 degrees (shaded center band)
ax.axhspan(1.6, 8, color='#fdbb84', alpha=0.5, label='Midfoot (1.6° to 8°)')

# Forefoot Zone: < 1.6 degrees (shaded lower zone)
ax.axhspan(y_min, 1.6, color='#e34a33', alpha=0.15, label='Forefoot (< 1.6°)')

# -------------------------------------------------------------------------
# 5. PLOT STRIDE VARIABILITY (INDIVIDUAL TRAJECTORIES)
# -------------------------------------------------------------------------
# Plot each paired stride as a subtle background line to prevent visual crowding
for i in range(n_strides):
    # Draw line connecting Left Stride(i) to Right Stride(i)
    ax.plot([x_left, x_right], [left_fsa[i], right_fsa[i]], 
            color='grey', alpha=0.25, linewidth=1.2, zorder=2)
    
    # Place a small dot at each stride endpoint for data transparency
    ax.scatter([x_left, x_right], [left_fsa[i], right_fsa[i]], 
               color='grey', alpha=0.3, s=15, zorder=2)

# -------------------------------------------------------------------------
# 6. PLOT AGGREGATE METRICS (MEAN SLOPE & 95% CONFIDENCE INTERVALS)
# -------------------------------------------------------------------------
# Draw the bold primary slope line showing the structural asymmetry shift
ax.plot([x_left, x_right], [mean_l, mean_r], 
        color='#1f77b4', linewidth=3.5, marker='o', markersize=8, 
        zorder=4, label='Mean Strike Angle')

# Draw 95% CI vertical error bars over the Left mean point
ax.errorbar(x_left, mean_l, yerr=ci95_l, fmt='none', ecolor='#1f77b4', 
            elinewidth=4, capsize=6, capthick=2, zorder=5, label='95% Confidence Interval')

# Draw 95% CI vertical error bars over the Right mean point
ax.errorbar(x_right, mean_r, yerr=ci95_r, fmt='none', ecolor='#1f77b4', 
            elinewidth=4, capsize=6, capthick=2, zorder=5)

# -------------------------------------------------------------------------
# 7. TYPOGRAPHY, LABELS, AND CLEANUP
# -------------------------------------------------------------------------
# Format X and Y axes labels clearly
ax.set_xticks([x_left, x_right])
ax.set_xticklabels(['Left Leg', 'Right Leg'], fontsize=12, fontweight='bold')
ax.set_ylabel('Foot Strike Angle (degrees)', fontsize=12, fontweight='bold')

# Set descriptive clinical title
ax.set_title('Bilateral Foot Strike Angle Profile & Classification\n(20-Stride Analysis with 95% Confidence Intervals)', 
             fontsize=12, fontweight='bold', pad=15)

# Add explicit classification watermark text labels inside each zone region
ax.text(1.35, 16.5, 'REARFOOT', fontsize=11, fontweight='bold', color='#b35806', ha='right', va='center')
ax.text(1.35, 4.8, 'MIDFOOT', fontsize=11, fontweight='bold', color='#d8b365', ha='right', va='center')
ax.text(1.35, -11.5, 'FOREFOOT', fontsize=11, fontweight='bold', color='#d73027', ha='right', va='center')

# Polish chart borders (remove top/right spines for modern scientific theme)
ax.grid(axis='y', linestyle='--', alpha=0.4)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_linewidth(1.2)
ax.spines['left'].set_linewidth(1.2)

# Deduplicate legend labels (avoids showing background band labels repeatedly)
handles, labels = ax.get_legend_handles_labels()
unique_legend_map = dict(zip(labels, handles))
ax.legend(unique_legend_map.values(), unique_legend_map.keys(), 
          loc='lower left', frameon=True, facecolor='white', edgecolor='none')

# Cleanly render and export the high-resolution vector image
plt.tight_layout()
plt.savefig('foot_strike_slope_chart.png', dpi=300)
