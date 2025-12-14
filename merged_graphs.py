import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set a professional style
sns.set_style("whitegrid")

# 1. Load Data
try:
    merged = pd.read_csv('merged_co2_gdp_industry.csv')
except FileNotFoundError:
    # Creating dummy data for demonstration if file doesn't exist
    data = {
        'country_name': ['Region A', 'Region A', 'Region A', 'Region B', 'Region B', 'Region B', 'Region C', 'Region C', 'Region C'],
        'year': [2000, 2013, 2023, 2000, 2013, 2023, 2000, 2013, 2023],
        'gdp': [25000, 32000, 45000, 12000, 18000, 22000, 50000, 55000, 60000],
        'co2': [10.5, 11.2, 9.8, 5.2, 7.8, 8.5, 15.1, 14.2, 12.5]
    }
    merged = pd.DataFrame(data)
    print("Note: Using dummy data because file was not found.")

# 2. Filter & Prepare Data
years_to_compare = [2000, 2013, 2023]
df_filtered = merged[merged['year'].isin(years_to_compare)].copy()

# Use pivot_table to robustly handle data alignment
# This ensures that even if a year is missing for a region, the code won't break
gdp_pivot = df_filtered.pivot_table(index='country_name', columns='year', values='gdp')
co2_pivot = df_filtered.pivot_table(index='country_name', columns='year', values='co2')

regions = gdp_pivot.index
x = np.arange(len(regions))
width = 0.25  # Width of each bar

# 3. Create Plot (2 Subplots for Clarity)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

# --- Plot 1: GDP (Top Chart) ---
colors_gdp = ['#a8dadc', '#457b9d', '#1d3557'] # Shades of Blue
for i, year in enumerate(years_to_compare):
    # We use .get to handle cases where a specific year might be missing in the pivot
    data = gdp_pivot[year] if year in gdp_pivot.columns else [0]*len(regions)
    offset = (i - 1) * width  # Centers the group of 3 bars
    
    rects = ax1.bar(x + offset, data, width, label=str(year), color=colors_gdp[i], edgecolor='white')
    ax1.bar_label(rects, padding=3, fmt='{:,.0f}', fontsize=8, rotation=90) # Add values on bars

ax1.set_ylabel('GDP per Capita (US$)', fontweight='bold', fontsize=12)
ax1.set_title('Economic Growth: GDP per Capita Trends', fontsize=10, fontweight='bold', loc='left')
ax1.legend(title='Year', loc='upper left', bbox_to_anchor=(1, 1))
ax1.grid(True, axis='y', alpha=0.3)

# --- Plot 2: CO2 (Bottom Chart) ---
colors_co2 = ['#ffccd5', '#ff4d6d', '#800f2f'] # Shades of Red
for i, year in enumerate(years_to_compare):
    data = co2_pivot[year] if year in co2_pivot.columns else [0]*len(regions)
    offset = (i - 1) * width
    
    rects = ax2.bar(x + offset, data, width, label=str(year), color=colors_co2[i], edgecolor='white')
    # Optional: Add labels only if bars are tall enough to avoid clutter
    # ax2.bar_label(rects, padding=3, fmt='{:.1f}', fontsize=8) 

ax2.set_ylabel('CO2 Emissions (t/capita)', fontweight='bold', fontsize=12)
ax2.set_title('Environmental Impact: CO2 per Capita Trends', fontsize=10, fontweight='bold', loc='left')
ax2.set_xticks(x)
ax2.set_xticklabels(regions, rotation=45, ha='right', fontsize=11)
ax2.legend(title='Year', loc='upper left', bbox_to_anchor=(1, 1))
ax2.grid(True, axis='y', alpha=0.3)

# 4. Final Layout Adjustments
plt.suptitle(f'Regional Comparison: Economy vs Emissions ({", ".join(map(str, years_to_compare))})', 
             fontsize=16, fontweight='bold', y=0.98)
plt.tight_layout()

# Save
filename = 'co2_gdp_comparison_refined.png'
plt.savefig(filename, dpi=300, bbox_inches='tight')
plt.show()

print(f"✓ Visualization saved as {filename}")