
import pandas as pd

co2 = pd.read_csv("regions_only_2000_2023.csv")
gdp = pd.read_csv("cleaned_GDP_data_2000_2023.csv")
industry = pd.read_csv("cleaned_industryGDP_data_2000_2023.csv")

# Years
years = [str(y) for y in range(2000, 2024)]


# Convert wide → long
co2_long = co2.melt(id_vars=["country_name"], 
                    value_vars=years, 
                    var_name="year", 
                    value_name="co2")

gdp_long = gdp.melt(id_vars=["country_name"], 
                    value_vars=years, 
                    var_name="year", 
                    value_name="gdp")

industry_long = industry.melt(id_vars=["country_name"], 
                              value_vars=years, 
                              var_name="year", 
                              value_name="industry_gdp")


# Merge all datasets
merged = co2_long.merge(gdp_long, on=["country_name", "year"])
merged = merged.merge(industry_long, on=["country_name", "year"])

# Convert year to numeric
merged["year"] = merged["year"].astype(int)

# Drop rows with missing data
merged = merged.dropna()

print("Merged data shape:", merged.shape)
print(merged.head())

import matplotlib.pyplot as plt

region = "Europe & Central Asia"
subset = merged[merged["country_name"] == region]

plt.scatter(subset["gdp"], subset["co2"])
plt.title(f"CO2 vs GDP: {region}")
plt.xlabel("GDP")
plt.ylabel("CO2")
plt.savefig(f"CO2_vs_GDP_{region.replace(' ', '_')}.png", dpi=300) 
plt.show()



plt.scatter(subset["gdp"], subset["co2"])
plt.xscale('log')
plt.title(f"CO2 vs GDP: {region} (log scale)")
plt.xlabel("GDP (log scale)")
plt.ylabel("CO2")
plt.savefig(f"CO2_vs_GDP_{region.replace(' ', '_')}_log.png", dpi=300)
plt.show()



import seaborn as sns

sns.scatterplot(data=merged, x="gdp", y="co2", hue="country_name")
plt.title("CO2 vs GDP by Region")
plt.savefig("CO2_vs_GDP_by_region.png", dpi=300)
plt.show()


for region in merged["country_name"].unique():
    subset = merged[merged["country_name"] == region]
    plt.scatter(subset["industry_gdp"], subset["co2"], label=region)

plt.xlabel("Industry GDP Share (%)")
plt.ylabel("CO2 Emissions")
plt.title("CO2 vs Industry GDP Share by Region")
plt.legend()
plt.savefig("CO2_vs_Industry_GDP_by_region.png", dpi=300)
plt.show()




import statsmodels.api as sm

print("\nRegression results: CO2 Industry GDP Share by region\n")

regions = merged["country_name"].unique()

for region in regions:
    subset = merged[merged["country_name"] == region]
    
    X = subset["industry_gdp"]
    y = subset["co2"]
    
    X = sm.add_constant(X)  # adds intercept
    
    model = sm.OLS(y, X).fit()
    
    print(f"\nRegion: {region}")
    print(model.summary().tables[1])
