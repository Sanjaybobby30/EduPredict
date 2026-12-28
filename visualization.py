"""Plot the numeric features and their correlations with exam scores."""
import matplotlib.pyplot as plt
import seaborn as sns
from data_analysis import FEATURES, TARGET, ROOT, read_clean

if __name__ == "__main__":
    data = read_clean(ROOT/"cleaned_data.csv")
    fig, axes = plt.subplots(2, 2, figsize=(12, 9), layout="constrained")
    for ax, key in zip(axes.flat, FEATURES):
        sns.scatterplot(data=data, x=key, y=TARGET, ax=ax, s=10, alpha=.2)
    sns.heatmap(data.corr(), annot=True, vmin=-1, vmax=1, cmap="vlag", ax=axes[1,1])
    fig.savefig(ROOT/"visualization.png", dpi=150)
