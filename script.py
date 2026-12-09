# Import libraries

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Question 1

df = pd.read_csv("pumpkins_datasets/pumpkins_03.csv")

# Remove rows with missing values
df = df.dropna(
    subset=[
        "weight_lbs",
        "est_weight",
        "country",
        "variety"
    ]
)

# Question 2
heaviest_pumpkin = df.loc[df["weight_lbs"].idxmax()]

print("\nHeaviest pumpkin:")
print(heaviest_pumpkin)

# Question 3
def lbs_to_kg(weight_lbs):
    return weight_lbs * 0.453592

df["weight_kg"] = df["weight_lbs"].apply(lbs_to_kg)

# Question 4

df["weight_class"] = pd.cut(
    df["weight_lbs"],
    bins=[-float("inf"), 1000, 2000, float("inf")],
    labels=["light", "medium", "heavy"]
)

df["weight_class"] = pd.Categorical(
    df["weight_class"],
    categories=["light", "medium", "heavy"],
    ordered=True
)

# Question 5
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="est_weight",
    y="weight_lbs",
    hue="weight_class",
    alpha=0.7
)

plt.xlabel("Estimated Weight (lbs)")
plt.ylabel("Actual Weight (lbs)")
plt.title("Estimated Weight vs Actual Pumpkin Weight")

plt.tight_layout()
plt.savefig("question5_scatterplot.png")

plt.close()

# Question 6
selected_countries = ["United States", "Canada", "Germany"]

filtered_df = df[df["country"].isin(selected_countries)]

filtered_df.to_csv("pumpkins_filtered.csv", index=False)

# Question 7a
country_mean_weight = (
    filtered_df.groupby("country")["weight_lbs"]
    .mean()
    .sort_values(ascending=False)
)

print("Mean pumpkin weight by country:")
print(country_mean_weight)

highest_mean_country = country_mean_weight.idxmax()

print("\nCountry with the highest mean pumpkin weight:")
print(highest_mean_country)


# Question 7b
variety_mean_weight = (
    filtered_df.groupby(["country", "variety"])["weight_lbs"]
    .mean()
    .sort_values()
)

print("\nMean pumpkin weight for each variety in each country:")
print(variety_mean_weight)

lowest_variety_country = variety_mean_weight.idxmin()
lowest_mean_weight = variety_mean_weight.min()

print("\nVariety and country with the lowest mean pumpkin weight:")
print(lowest_variety_country)

print("\nLowest mean weight:")
print(round(lowest_mean_weight, 2))

# Question 8
plt.figure(figsize=(10, 6))

sns.boxplot(
    data=filtered_df,
    x="country",
    y="weight_lbs"
)

plt.xlabel("Country")
plt.ylabel("Pumpkin Weight (lbs)")
plt.title("Pumpkin Weight Distribution by Country")

plt.tight_layout()

plt.savefig("question8_boxplot.png")

plt.close()

# Question 9
g = sns.catplot(
    data=filtered_df,
    x="country",
    y="weight_lbs",
    col="variety",
    kind="box",
    col_wrap=4,
    height=4,
    sharey=True
)

g.set_axis_labels(
    "Country",
    "Pumpkin Weight (lbs)"
)

g.set_titles("{col_name}")

g.savefig("question9_facetplot.png")

plt.close()
