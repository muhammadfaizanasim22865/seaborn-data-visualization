# Shows distribution of numerical value

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='darkgrid')

sns.histplot(df['Salary'],bins=6,edgecolor='black')

plt.title("Salary Distribution")

plt.savefig('histplot_of_Country.png')

plt.show()