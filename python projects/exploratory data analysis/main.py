import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt

sb.set_theme(style="whitegrid", palette="viridis")

df = sb.load_dataset("iris")
print(df.info())
print(df.describe().round(2))
print(df.groupby("species").mean())
corr_matrix = df.select_dtypes(include="number").corr().round(2)
print(corr_matrix)

fig,axes = plt.subplots(2,2,figsize=(12,8))

# 3a. Histograms for all 4 numerical features split by species
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
features = ["sepal_length", "sepal_width", "petal_length", "petal_width"]

for ax, feature in zip(axes.flatten(), features):
    sb.histplot(
        data=df, 
        x=feature, 
        hue="species", 
        kde=True, 
        element="step", 
        ax=ax
    )
    ax.set_title(f"Distribution of {feature.replace('_', ' ').title()}")

plt.tight_layout()
plt.show()

# 3b. Multi-class scatter chart matrix (Pairplot)
pair_grid = sb.pairplot(df, hue="species", diag_kind="hist", corner=True)
pair_grid.fig.suptitle("Multi-Class Feature Relationships (Iris Dataset)", y=1.02)
plt.show()

# Bonus: Correlation Heatmap
plt.figure(figsize=(7, 5))
sb.heatmap(corr_matrix, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Feature Correlation Matrix")
plt.show()