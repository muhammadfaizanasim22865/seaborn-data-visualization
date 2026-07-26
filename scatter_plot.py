# Relationship between two numerical columns

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.scatterplot(x='Age',y='Salary',data=df)

plt.title("Age vs Salary")

plt.savefig('Age_Vs_Salary_by_Scatterplot.png')

plt.show()
