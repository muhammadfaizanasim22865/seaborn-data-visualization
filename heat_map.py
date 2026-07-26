# Visualise correlation matrix

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

corr = df.select_dtypes(include='number').corr()

sns.heatmap(corr,annot=True,cmap='coolwarm')

plt.title('Dataset heatmap')

plt.savefig('Dataset_heatmap.png')

plt.show()