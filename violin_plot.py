# Shows distribution + density + outliers


import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.violinplot(x='Purchased',y='Salary',data=df,color='skyblue')

plt.title('relation of salary and purchased')

plt.savefig('salary_vs_purchased_violinplot.png')

plt.show()
