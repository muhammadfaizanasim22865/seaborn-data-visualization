# Seaborn Data Visualization

A collection of Python scripts exploring a small customer dataset (`Country`, `Age`, `Salary`, `Purchased`) through Seaborn's statistical plotting API. Each script is self-contained, reads `Dataset.csv`, and saves its output as a PNG in this folder.

## Dataset

`Dataset.csv` contains 10 customer records:

| Country | Age | Salary | Purchased |
|---|---|---|---|
| France  | 44 | 72000 | No  |
| Spain   | 27 | 48000 | Yes |
| Germany | 30 | 54000 | No  |
| Spain   | 38 | 61000 | No  |
| Germany | 40 | 59000 | Yes |
| France  | 35 | 58000 | Yes |
| Spain   | 42 | 52000 | No  |
| France  | 48 | 79000 | Yes |
| Germany | 50 | 83000 | No  |
| France  | 37 | 67000 | Yes |

## Project Structure

```
Seaborn/
├── Age_Vs_Salary_by_scatterplot.png
├── bar_plot.py
├── box_plot.py
├── count_plot_of_Country.png
├── count_plot.py
├── coutry_vs_salary_barplot.png
├── Dataset_heatmap.png
├── Dataset_hetmap.png
├── dataset_pairplot_w.r.t_Purchased.png
├── Dataset.csv
├── heat_map.py
├── histplot_of_Country.png
├── histplot.py
├── KDE_plot_of_Country.png
├── kde_plot.py
├── line_plot.py
├── pair_plot.py
├── Salary_box_plot.png
├── Salary_Trends_by_line_plot.png
├── salary_vs_purchased_violinplot.png
├── scatter_plot.py
└── violin_plot.py
```

## Scripts & Outputs

| Script | Plot Type | Output | What It Shows |
|---|---|---|---|
| `bar_plot.py` | Bar plot | `coutry_vs_salary_barplot.png` | Average salary compared across countries |
| `box_plot.py` | Box plot | `Salary_box_plot.png` | Spread, median, and outliers in the salary distribution |
| `count_plot.py` | Count plot | `count_plot_of_Country.png` | Number of records per country |
| `heat_map.py` | Heatmap | `Dataset_heatmap.png`, `Dataset_hetmap.png` | Correlation between numeric features, and a country/purchase breakdown |
| `histplot.py` | Histogram | `histplot_of_Country.png` | Frequency distribution of records by country |
| `kde_plot.py` | KDE plot | `KDE_plot_of_Country.png` | Smoothed density estimate of the country distribution |
| `line_plot.py` | Line plot | `Salary_Trends_by_line_plot.png` | Salary trend across the dataset |
| `pair_plot.py` | Pair plot | `dataset_pairplot_w.r.t_Purchased.png` | Pairwise relationships between all numeric features, colored by `Purchased` |
| `scatter_plot.py` | Scatter plot | `Age_Vs_Salary_by_scatterplot.png` | Relationship between age and salary |
| `violin_plot.py` | Violin plot | `salary_vs_purchased_violinplot.png` | Salary distribution split by purchase decision |

## Requirements

```
pandas
seaborn
matplotlib
```

Install with:

```bash
pip install pandas seaborn matplotlib
```

## Usage

Run any script directly to regenerate its plot:

```bash
python bar_plot.py
python box_plot.py
python count_plot.py
python heat_map.py
python histplot.py
python kde_plot.py
python line_plot.py
python pair_plot.py
python scatter_plot.py
python violin_plot.py
```

Each script loads `Dataset.csv` from the same directory and saves its figure as a `.png` in place, overwriting the existing file.

## Sample Output

<p align="center">
  <img src="dataset_pairplot_w.r.t_Purchased.png" alt="Pairplot" width="600"/>
</p>

## License

This project is intended for learning and demonstration purposes.
