import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic dataset
np.random.seed(42)  # for reproducibility
num_songs = 20
data = {
    'Tempo': np.random.randint(60, 180, num_songs),
    'Key': np.random.choice(['C', 'G', 'D', 'A', 'E', 'B', 'F#', 'Db', 'Ab', 'Eb', 'Bb', 'F'], num_songs),
    'Mode': np.random.choice(['Major', 'Minor'], num_songs),
    'Complexity': np.random.randint(1, 11, num_songs), # Scale of 1-10
    'Perceived_Enjoyment': np.random.randint(1, 6, num_songs) # Scale of 1-5
}
df = pd.DataFrame(data)


# Exploratory Data Analysis
print("Descriptive Statistics:\n", df.describe())

# Histograms
df.hist(figsize=(10, 8))
plt.suptitle('Histograms of Compositional Parameters', fontsize=16)
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('histograms.png')
plt.close()


# Scatter plots to explore correlations
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Tempo', y='Perceived_Enjoyment', data=df, hue='Mode')
plt.title('Tempo vs. Perceived Enjoyment')
plt.savefig('scatter_tempo_enjoyment.png')
plt.close()

plt.figure(figsize=(10, 6))
sns.scatterplot(x='Complexity', y='Perceived_Enjoyment', data=df, hue='Mode')
plt.title('Complexity vs. Perceived Enjoyment')
plt.savefig('scatter_complexity_enjoyment.png')
plt.close()


# Box plots to compare perceived enjoyment across modes
plt.figure(figsize=(8, 6))
sns.boxplot(x='Mode', y='Perceived_Enjoyment', data=df)
plt.title('Perceived Enjoyment by Mode')
plt.savefig('boxplot_mode_enjoyment.png')
plt.close()

print("EDA complete. Plots saved to 'histograms.png', 'scatter_tempo_enjoyment.png', 'scatter_complexity_enjoyment.png', and 'boxplot_mode_enjoyment.png'")

#Further analysis could involve correlation matrices, more sophisticated visualizations, and statistical tests.  This is a basic example.