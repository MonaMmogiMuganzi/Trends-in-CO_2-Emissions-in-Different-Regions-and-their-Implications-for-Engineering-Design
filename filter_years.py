import pandas as pd

df = pd.read_csv("cleaned_climate_data.csv")

# Generate a list of year columns you want to keep
keep_years = [str(year) for year in range(2000, 2024)]

# ALWAYS keep metadata columns like country_name
meta_cols = ['country_name', 'country_code', 'indicator_name', 'indicator_code']

# Keep only meta columns + 2000–2023 columns
df_filtered = df[meta_cols + keep_years]

# Save the result
df_filtered.to_csv("filtered_2000_2023.csv", index=False)

print(df_filtered.head())
