# Sea Level Predictor

This project analyzes the global average sea level change since 1880 and predicts sea level rise through the year 2050 using linear regression.

## Project Structure

```
sea/
├── data/
│   └── epa-sea-level.csv
├── src/
│   ├── main.py
│   └── sea_level_predictor.py
├── tests/
│   └── test_module.py
├── requirements.txt
└── sea_level_plot.png
```

## Requirements

- Python 3.8 or higher
- [pip](https://pip.pypa.io/en/stable/)

Install dependencies with:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

1. Ensure the `epa-sea-level.csv` file is located in the `data/` directory.
2. Run the main script from the project root:

```bash
python src/main.py
```

This will generate the `sea_level_plot.png` file in the project root, which includes:
- Original data points (blue scatter plot)
- Best fit line for all data (1880–2050, red line)
- Best fit line for data from 2000 onwards (2000–2050, green line)

## Testing

To run the automated tests:

```bash
pytest tests/test_module.py
```

The tests check that:
- The main function returns a `matplotlib.axes.Axes` object.
- The `sea_level_plot.png` file is created successfully.

## Data Source

- [EPA - Sea Level](https://www.epa.gov/climate-indicators/sea-level)

---

This project was developed as part of the freeCodeCamp Python Data Analysis curriculum.