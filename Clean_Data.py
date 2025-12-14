import pandas as pd

# Load the data
file_path = 'API_EN.GHG.CO2.PC.CE.AR5_DS2_en_csv_v2_127841.csv'  # replace if needed

# Try skipping the first 4 rows (adjust if needed)
df = pd.read_csv(file_path, skiprows=4)

# Display the initial shape
print("Initial shape:", df.shape)
print(df.head())

# Drop the empty column if present
if 'Unnamed: 5' in df.columns:
    df = df.drop(columns=['Unnamed: 5'])

# Standardize column names
df.columns = df.columns.str.lower().str.replace(' ', '_')

# Remove empty rows
df = df.dropna(how='all')

# Show cleaned shape and save
print("Cleaned shape:", df.shape)
df.to_csv('cleaned_climate_data.csv', index=False)
