# Detect outliers


import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.boxplot(y='Salary',data=df,color='orange')

plt.title('box plot of salary')

plt.savefig('Salary_box_plot.png')

plt.show()