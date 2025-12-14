import pandas as pd

# Load CSVs
co2 = pd.read_csv('regions_only_2000_2023.csv')  # if necessary
gdp = pd.read_csv('cleaned_GDP_data_2000_2023.csv')
industry_gdp = pd.read_csv('cleaned_industryGDP_data_2000_2023.csv')

# Columns to keep
years = [str(y) for y in range(2000, 2024)]
cols_to_keep = ['country_name'] + years

# Keep only relevant columns
co2 = co2[cols_to_keep]
gdp = gdp[cols_to_keep]
industry_gdp = industry_gdp[cols_to_keep]

# Convert from wide to long format
co2_long = co2.melt(id_vars='country_name', value_vars=years, var_name='year', value_name='co2')
gdp_long = gdp.melt(id_vars='country_name', value_vars=years, var_name='year', value_name='gdp')
industry_long = industry_gdp.melt(id_vars='country_name', value_vars=years, var_name='year', value_name='industry_gdp')

# Convert year to numeric
for df in [co2_long, gdp_long, industry_long]:
    df['year'] = df['year'].astype(int)

# Merge
merged = pd.merge(co2_long, gdp_long, on=['country_name', 'year'])
merged = pd.merge(merged, industry_long, on=['country_name', 'year'])
merged.to_csv('merged_co2_gdp_industry.csv', index=False)

print(merged.head())
