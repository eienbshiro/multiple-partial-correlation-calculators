# Partial and Multiple Correlation Calculator

A Flask web app that computes partial and multiple correlation for three variables, using either Pearson or rank correlation. Made as our final project for MATH6 (Advanced Statistics), A.Y. 2025-2026.

![Calculator showing a Pearson partial correlation result](screenshots/result.png)

## Features

- Partial or multiple correlation, using Pearson or rank correlation
- Custom column labels, so you choose which variables to compare
- Data table, plus a rank and squared-difference table for rank correlation
- Each coefficient shown to 2 decimal places (simple coefficients and final results are interpreted)
- Statistics written from scratch, as required by the course: no NumPy or SciPy (only `math` for square roots)

## Run it

Requires Python 3.

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000. The layout is designed for a 1920px-wide screen.

## How to use

1. Enter a number label for each X column (for example, 2 and 3). Y is always 1.
2. Enter the values for Y and both X columns, separated by spaces.
3. Choose Pearson or rank, then partial or multiple.
4. Click **Compute**.

## Sample data

| Field | Values |
|---|---|
| X labels | `2` and `3` |
| Y | `70 80 40 70 50 95 75 70 70 70 70 70 80 60 60` |
| Second column (X) | `41.2 68.3 22.4 56.7 42.2 86.1 50.3 35.7 44.4 47.5 38.5 46.7 54.2 43.1 44.7` |
| Third column (X) | `2.9 3.5 2.5 3.1 3.3 4 3.7 2.9 3 3.1 2.7 2.8 2.5 3.1 4.2` |

Pearson partial correlation gives **r12.3 = 0.84**, which matches our Excel computation.

## Authors

- Donn Ronniel G. Salapong
- Mikko Erron C. Briones
