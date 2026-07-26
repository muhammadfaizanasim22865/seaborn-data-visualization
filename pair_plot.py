# Relationship between every numeric column

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.pairplot(df,hue='Purchased') # hue='Purchased' means based on purchased or not

plt.title('pairplot of dataset w.r.t Purchased')

plt.savefig('dataset_pairplot_w.r.t_Purchased.png')

plt.show()

