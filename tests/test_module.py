import os
import sys
import matplotlib
matplotlib.use('Agg')  # To avoid issues in headless environments

# Add src path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from sea_level_predictor import draw_plot

def test_draw_plot_returns_axes():
    ax = draw_plot()
    from matplotlib.axes import Axes
    assert isinstance(ax, Axes), "draw_plot() should return a matplotlib.axes.Axes object"

def test_sea_level_plot_file_created():
    # Remove the file if it exists
    plot_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../sea_level_plot.png'))
    if os.path.exists(plot_path):
        os.remove(plot_path)
    draw_plot()
    assert os.path.exists(plot_path), "The file sea_level_plot.png should be created by draw_plot()"