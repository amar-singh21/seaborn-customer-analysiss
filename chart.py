import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Professional styling
sns.set_style("whitegrid")
sns.set_context("talk")

# Generate synthetic data
df = pd.DataFrame({
    "Category": ["Electronics", "Clothing", "Home & Kitchen", "Sports", "Books"],
    "Satisfaction": [8.2, 7.5, 8.8, 7.9, 8.4]
})

# Set figure size (8x8 inches at 64 dpi = 512x512 px)
plt.figure(figsize=(8, 8), dpi=64)

# Create Seaborn barplot
sns.barplot(
    x="Category",
    y="Satisfaction",
    data=df,
    hue="Category",       # fixes the FutureWarning
    palette="viridis",
    legend=False
)

# Labels and title
plt.title("Average Customer Satisfaction by Product Category", fontsize=16)
plt.xlabel("Product Category", fontsize=12)
plt.ylabel("Satisfaction Score", fontsize=12)

# Save as PNG (in current working directory, exactly 512x512)
plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
