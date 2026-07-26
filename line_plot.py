# Trend between values

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.lineplot(x=df.index ,y='Salary',data=df,marker='o')

plt.title('Salary Trends')

plt.savefig('Salary_Trends_by_line_plot.png')

plt.show()

