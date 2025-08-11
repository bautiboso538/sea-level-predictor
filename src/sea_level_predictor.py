import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
   
    csv_path = os.path.join(os.path.dirname(__file__), '../data/epa-sea-level.csv')
    df = pd.read_csv(csv_path)

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], label='Original Data', color='blue')

    # Line of best fit for all data
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred = pd.Series(range(1880, 2051))
    y_pred = res_all.slope * x_pred + res_all.intercept
    plt.plot(x_pred, y_pred, 'r', label='Best Fit Line 1880-2050')

    # Line of best fit from year 2000
    df_2000 = df[df['Year'] >= 2000]
    res_2000 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    x_pred_2000 = pd.Series(range(2000, 2051))
    y_pred_2000 = res_2000.slope * x_pred_2000 + res_2000.intercept
    plt.plot(x_pred_2000, y_pred_2000, 'green', label='Best Fit Line 2000-2050')

    # Labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return
    plot_path = os.path.join(os.path.dirname(__file__), '../sea_level_plot.png')
    plt.savefig(plot_path)
    return plt.gca()