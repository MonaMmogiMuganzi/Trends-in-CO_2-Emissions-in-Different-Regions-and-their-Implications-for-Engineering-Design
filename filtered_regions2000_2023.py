import pandas as pd

# Load your dataset
df = pd.read_csv("cleaned_climate_data.csv")

# Define the names of the 6 regions 
regions_to_keep = [
    "North America",
    "Europe & Central Asia",
    "East Asia & Pacific",
    "Latin America & Caribbean",
    "Sub-Saharan Africa",
    "South Asia"
]

# Keep only rows where country_name is one of the regions
df_regions = df[df["country_name"].isin(regions_to_keep)]

# Create list of year columns you want to keep (2000–2023)
year_cols = [str(y) for y in range(2000, 2024)]

# Keep metadata + year columns
meta_cols = ["country_name", "country_code", "indicator_name", "indicator_code"]

df_final = df_regions[meta_cols + year_cols]

# Save cleaned dataset
df_final.to_csv("regions_only_2000_2023.csv", index=False)

print("Cleaning complete! Here is a preview:")
print(df_final.head())
