import pandas as pd


# FILE
file_path = 'API_NY.GDP.PCAP.KD_DS2_en_csv_v2_320674.csv'

# Correct region names we want
target_regions = {
    "north america": "North America",
    "europe & central asia": "Europe & Central Asia",
    "east asia & pacific": "East Asia & Pacific",
    "latin america & caribbean": "Latin America & Caribbean",
    "sub-saharan africa": "Sub-Saharan Africa",
    "south asia": "South Asia"
}


# YEARS WE WANT
years_to_keep = [str(y) for y in range(2000, 2024)]   # 2000–2023



# LOAD RAW DATA
df = pd.read_csv(file_path, skiprows=4)
print("Initial shape:", df.shape)

# Remove fully empty columns & unnamed columns
df = df.dropna(axis=1, how='all')
df = df.loc[:, ~df.columns.str.contains("Unnamed")]

# STANDARDIZE COLUMN NAMES
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")


# FIX REGION NAME SPELLINGS
# Make a clean lowercase version to match against
df['country_name_clean'] = df['country_name'].str.lower().str.strip()

# Create a mapping for replacements
df['country_name'] = df['country_name_clean'].map(target_regions)

# Keep only rows where mapping succeeded
df = df[df['country_name'].notna()]

# Remove helper column
df = df.drop(columns=['country_name_clean'])


# KEEP ONLY NEEDED COLUMNS
cols_to_keep = ['country_name', 'country_code', 'indicator_name', 'indicator_code'] + years_to_keep
df = df[cols_to_keep]


# DROP ROWS WITH NO DATA (just in case)
df = df.dropna(how='all', subset=years_to_keep)


# SAVE CLEANED FILE
df.to_csv('cleaned_GDP_data_2000_2023.csv', index=False)

print("Cleaned shape:", df.shape)
print(df.head())
