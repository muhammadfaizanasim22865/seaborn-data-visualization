# Shows the count of each category

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='darkgrid')

sns.countplot(x='Country', data=df) # upon x-axis plotting

plt.title("Count by Category")

plt.savefig('count_plot_of_Country.png')

plt.show()
