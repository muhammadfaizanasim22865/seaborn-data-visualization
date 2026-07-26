# Shows smooth probability distribution


import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Dataset.csv')

sns.set_theme(style='whitegrid')

sns.kdeplot(df['Age'],fill=True,color='red')


plt.title("Age Density Distribution")

plt.savefig('KDE_plot_of_Country.png')

plt.show()