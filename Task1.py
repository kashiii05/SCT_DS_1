import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Sample dataset - India's population distribution by age (2022)
data = {
    'Age Group': ['0-20 Years', '21-64 Years', '65+ Years'],
    'Population (Millions)': [512, 807, 98],
    'Percentage': [36.1, 57.0, 6.9]
}

df = pd.DataFrame(data)

# Calculate colors
colors = ['#FFD700', '#1E90FF', '#FF1493']  # Yellow, Blue, Pink

# Create figure with subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("India's Population Distribution by Age in 2022", 
             fontsize=18, fontweight='bold', y=0.98)

# 1. Bar Chart
bars = ax1.bar(df['Age Group'], df['Population (Millions)'], 
               color=colors, edgecolor='white', linewidth=2)

# Add value labels on bars
for bar, pop, pct in zip(bars, df['Population (Millions)'], df['Percentage']):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(pop)} Mn\n{pct}%',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

ax1.set_xlabel('Age Group', fontsize=12, fontweight='bold')
ax1.set_ylabel('Population (Millions)', fontsize=12, fontweight='bold')
ax1.set_title('Bar Chart', fontsize=14, fontweight='bold', pad=20)
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.set_ylim(0, max(df['Population (Millions)']) * 1.15)

# 2. Histogram-style visualization (Pie chart as shown in sample)
wedges, texts, autotexts = ax2.pie(df['Population (Millions)'], 
                                     labels=df['Age Group'],
                                     colors=colors,
                                     autopct='%1.1f%%',
                                     startangle=90,
                                     textprops={'fontsize': 11, 'fontweight': 'bold'})

# Add population values
for i, (wedge, pop) in enumerate(zip(wedges, df['Population (Millions)'])):
    angle = (wedge.theta2 - wedge.theta1) / 2. + wedge.theta1
    x = np.cos(np.radians(angle))
    y = np.sin(np.radians(angle))
    
ax2.set_title('Pie Chart Distribution', fontsize=14, fontweight='bold', pad=20)

# Add summary statistics
total_pop = df['Population (Millions)'].sum()
median_age = 28  # As shown in the image
stats_text = f'Total Population: {total_pop:.0f} Million ({total_pop/1000:.2f} Billion)\nMedian Age: {median_age} years'
fig.text(0.5, 0.02, stats_text, ha='center', fontsize=11, 
         bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.5))

plt.tight_layout(rect=[0, 0.05, 1, 0.96])
plt.show()

# Alternative: Age distribution histogram with continuous data
print("\n" + "="*50)
print("ALTERNATIVE: Histogram for Continuous Age Data")
print("="*50)

# Generate sample continuous age data
np.random.seed(42)
ages = []
# 0-20 years: 36.1%
ages.extend(np.random.uniform(0, 21, int(36.1 * 100)))
# 21-64 years: 57.0%
ages.extend(np.random.uniform(21, 65, int(57.0 * 100)))
# 65+ years: 6.9%
ages.extend(np.random.uniform(65, 90, int(6.9 * 100)))

ages = np.array(ages)

# Create histogram
fig, ax = plt.subplots(figsize=(12, 6))
n, bins, patches = ax.hist(ages, bins=20, edgecolor='white', linewidth=1.5, alpha=0.8)

# Color code the bins
for i, patch in enumerate(patches):
    if bins[i] < 21:
        patch.set_facecolor('#FFD700')
    elif bins[i] < 65:
        patch.set_facecolor('#1E90FF')
    else:
        patch.set_facecolor('#FF1493')

ax.set_xlabel('Age', fontsize=13, fontweight='bold')
ax.set_ylabel('Frequency', fontsize=13, fontweight='bold')
ax.set_title("India's Population Age Distribution - Histogram", 
             fontsize=16, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3, linestyle='--')

# Add legend
from matplotlib.patches import Rectangle
legend_elements = [Rectangle((0,0),1,1, facecolor='#FFD700', label='0-20 Years'),
                   Rectangle((0,0),1,1, facecolor='#1E90FF', label='21-64 Years'),
                   Rectangle((0,0),1,1, facecolor='#FF1493', label='65+ Years')]
ax.legend(handles=legend_elements, loc='upper right', fontsize=11)

plt.tight_layout()
plt.show()

# Print summary statistics
print(f"\nSummary Statistics:")
print(f"Mean Age: {ages.mean():.1f} years")
print(f"Median Age: {np.median(ages):.1f} years")
print(f"Total Sample Size: {len(ages)}")
print(f"\nAge Group Distribution:")
print(df.to_string(index=False))