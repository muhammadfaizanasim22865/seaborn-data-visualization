# Shows average values for categories
#---> Unlike Matplotlib's bar(), this automatically calculates the mean


import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.barplot(x='Country',y='Salary',data=df)

plt.title('Bar plot of country vs Salary')

plt.savefig('coutry_vs_salary_barplot.png')

plt.show()
