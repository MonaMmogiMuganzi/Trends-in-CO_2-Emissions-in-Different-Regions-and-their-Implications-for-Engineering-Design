import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Load your data
df = pd.read_csv('cleaned_climate_data.csv')

# Select the 6 major regions
regions = ['NAC', 'ECS', 'EAS', 'LCN', 'SSF', 'SAS']
region_names = {
    'NAC': 'North America',
    'ECS': 'Europe & Central Asia',
    'EAS': 'East Asia & Pacific',
    'LCN': 'Latin America & Caribbean',
    'SSF': 'Sub-Saharan Africa',
    'SAS': 'South Asia'
}

# Filter for selected regions
region_data = df[df['country_code'].isin(regions)].copy()

# Focus on years 2000-2023
year_columns = [str(year) for year in range(2000, 2024)]

print("="*60)
print("SUMMARY STATISTICS (2000-2023)")
print("="*60)

# Calculate statistics for each region
stats_list = []
for code in regions:
    region_row = region_data[region_data['country_code'] == code]
    values = []
    for year in year_columns:
        val = region_row[year].values[0]
        if pd.notna(val):
            values.append(float(val))
    
    if len(values) > 0:
        mean_val = np.mean(values)
        median_val = np.median(values)
        std_val = np.std(values)
        min_val = np.min(values)
        max_val = np.max(values)
        
        # Get 2000 and 2023 values
        val_2000 = float(region_row['2000'].values[0]) if pd.notna(region_row['2000'].values[0]) else values[0]
        val_2023 = float(region_row['2023'].values[0]) if pd.notna(region_row['2023'].values[0]) else values[-1]
        
        pct_change = ((val_2023 - val_2000) / val_2000) * 100
        
        stats_list.append({
            'Region': region_names[code],
            'Code': code,
            'Mean': f"{mean_val:.2f}",
            'Median': f"{median_val:.2f}",
            'Std Dev': f"{std_val:.2f}",
            'Min': f"{min_val:.2f}",
            'Max': f"{max_val:.2f}",
            '2000': f"{val_2000:.2f}",
            '2023': f"{val_2023:.2f}",
            'Change (%)': f"{pct_change:.1f}"
        })
        
        print(f"\n{region_names[code]} ({code}):")
        print(f"  Mean (2000-2023):  {mean_val:.2f} t CO2e/capita")
        print(f"  Median:            {median_val:.2f} t CO2e/capita")
        print(f"  Std Dev:           {std_val:.2f} t CO2e/capita")
        print(f"  Range:             {min_val:.2f} - {max_val:.2f} t CO2e/capita")
        print(f"  Year 2000:         {val_2000:.2f} t CO2e/capita")
        print(f"  Year 2023:         {val_2023:.2f} t CO2e/capita")
        print(f"  % Change:          {pct_change:+.1f}%")

# Create statistics DataFrame
stats_df = pd.DataFrame(stats_list)
print("\n" + "="*60)
print("STATISTICS TABLE")
print("="*60)
print(stats_df.to_string(index=False))

# VISUALIZATION 1: Time Series Plot (2000-2023)
print("\nGenerating Time Series Plot...")
plt.figure(figsize=(14, 8))

colors = ['#2563eb', '#dc2626', '#16a34a', '#ca8a04', '#9333ea', '#ea580c']

for idx, code in enumerate(regions):
    region_row = region_data[region_data['country_code'] == code]
    years = range(2000, 2024)
    values = []
    for year in years:
        val = region_row[str(year)].values[0]
        if pd.notna(val):
            values.append(float(val))
        else:
            values.append(np.nan)
    
    plt.plot(years, values, marker='o', linewidth=2.5, markersize=4, 
             label=region_names[code], color=colors[idx])

plt.xlabel('Year', fontsize=12, fontweight='bold')
plt.ylabel('CO2 Emissions (t CO2e/capita)', fontsize=12, fontweight='bold')
plt.title('CO2 Emissions Trends by Region (2000-2023)', fontsize=14, fontweight='bold', pad=20)
plt.legend(loc='best', fontsize=10, framealpha=0.9)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('time_series_plot.png', dpi=300, bbox_inches='tight')
print("✓ Saved: time_series_plot.png")

# VISUALIZATION 2: Box Plot Comparison
print("Generating Box Plot...")
plt.figure(figsize=(12, 8))

data_for_box = []
labels_for_box = []

for code in regions:
    region_row = region_data[region_data['country_code'] == code]
    values = []
    for year in year_columns:
        val = region_row[year].values[0]
        if pd.notna(val):
            values.append(float(val))
    data_for_box.append(values)
    labels_for_box.append(region_names[code])

box_plot = plt.boxplot(data_for_box, labels=labels_for_box, patch_artist=True)

# Color the boxes
for patch, color in zip(box_plot['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

plt.ylabel('CO2 Emissions (t CO2e/capita)', fontsize=12, fontweight='bold')
plt.title('Distribution of CO2 Emissions by Region (2000-2023)', fontsize=14, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('box_plot.png', dpi=300, bbox_inches='tight')
print("✓ Saved: box_plot.png")

# VISUALIZATION 3: Bar Chart (2000 vs 2023 Comparison)
print("Generating Bar Chart...")
plt.figure(figsize=(12, 8))

bar_data = []
for code in regions:
    region_row = region_data[region_data['country_code'] == code]
    val_2000 = float(region_row['2000'].values[0]) if pd.notna(region_row['2000'].values[0]) else 0
    val_2023 = float(region_row['2023'].values[0]) if pd.notna(region_row['2023'].values[0]) else 0
    bar_data.append({'Region': region_names[code], '2000': val_2000, '2023': val_2023})

bar_df = pd.DataFrame(bar_data)

x = np.arange(len(bar_df))
width = 0.35

fig, ax = plt.subplots(figsize=(12, 8))
bars1 = ax.bar(x - width/2, bar_df['2000'], width, label='2000', color='#3b82f6', alpha=0.8)
bars2 = ax.bar(x + width/2, bar_df['2023'], width, label='2023', color='#10b981', alpha=0.8)

ax.set_ylabel('CO2 Emissions (t CO2e/capita)', fontsize=12, fontweight='bold')
ax.set_title('Regional CO2 Emissions: 2000 vs 2023', fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(bar_df['Region'], rotation=45, ha='right')
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('bar_chart_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Saved: bar_chart_comparison.png")

# VISUALIZATION 4: Growth Rate Chart
print("Generating Growth Rate Chart...")
plt.figure(figsize=(12, 8))

growth_data = []
for code in regions:
    region_row = region_data[region_data['country_code'] == code]
    val_2000 = float(region_row['2000'].values[0]) if pd.notna(region_row['2000'].values[0]) else 0
    val_2023 = float(region_row['2023'].values[0]) if pd.notna(region_row['2023'].values[0]) else 0
    pct_change = ((val_2023 - val_2000) / val_2000) * 100 if val_2000 != 0 else 0
    growth_data.append({'Region': region_names[code], 'Growth': pct_change})

growth_df = pd.DataFrame(growth_data)

# Color bars based on positive/negative
bar_colors = ['#10b981' if x < 0 else '#ef4444' for x in growth_df['Growth']]

plt.barh(growth_df['Region'], growth_df['Growth'], color=bar_colors, alpha=0.8)
plt.xlabel('Percentage Change (%)', fontsize=12, fontweight='bold')
plt.title('CO2 Emissions Growth Rate by Region (2000-2023)', fontsize=14, fontweight='bold', pad=20)
plt.axvline(x=0, color='black', linestyle='-', linewidth=0.8)
plt.grid(True, alpha=0.3, axis='x')

# Add value labels
for idx, value in enumerate(growth_df['Growth']):
    plt.text(value, idx, f'  {value:.1f}%', va='center', fontweight='bold')

plt.tight_layout()
plt.savefig('growth_rate_chart.png', dpi=300, bbox_inches='tight')
print("✓ Saved: growth_rate_chart.png")

print("\n" + "="*60)
print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
print("="*60)
print("\nFiles created:")
print("  1. time_series_plot.png")
print("  2. box_plot.png")
print("  3. bar_chart_comparison.png")
print("  4. growth_rate_chart.png")
print("\nInsert these images into your report!")