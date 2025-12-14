import pandas as pd
from scipy.stats import shapiro, levene

#Load CSV (already filtered to regions)
df_final = pd.read_csv('regions_only_2000_2023.csv')  # replace with your file path

#Rename column for clarity
df_final = df_final.rename(columns={'country_name': 'Region'})

#List of year columns
years = [str(year) for year in range(2000, 2024)]

#Shapiro-Wilk test per region (using full region names)
print("Shapiro-Wilk Test per Region:")
for i, region in enumerate(df_final['Region']):
    data = df_final.iloc[i][years].values
    stat, p = shapiro(data)
    print(f'{region}: W={stat:.3f}, p={p:.3f}')

#Levene test for equal variances across regions
data_groups = [df_final.iloc[i][years].values for i in range(len(df_final))]
stat, p = levene(*data_groups)
print(f'\nLevene test for equal variances: W={stat:.3f}, p={p:.3f}')
