<p align="center"><img src="banner.svg" alt="Multiple and Partial Correlation Calculator" width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/Python-3-257c3c?style=flat-square&logo=python&logoColor=ffffff&labelColor=2a2a2a" alt="Python 3"> <img src="https://img.shields.io/badge/Flask-3.0+-257c3c?style=flat-square&logo=flask&logoColor=ffffff&labelColor=2a2a2a" alt="Flask 3.0+"> <img src="https://img.shields.io/badge/Statistics-from_scratch-257c3c?style=flat-square&logoColor=ffffff&labelColor=2a2a2a" alt="Statistics from scratch"> <img src="https://img.shields.io/badge/Course-MATH6-257c3c?style=flat-square&logoColor=ffffff&labelColor=2a2a2a" alt="Course MATH6"></p>

A web app built with Flask that computes partial and multiple correlation for three variables, using either Pearson or rank correlation.

Final project of **Donn Ronniel G. Salapong** and **Mikko Erron C. Briones** for **MATH6 (Advanced Statistics)**, made during A.Y. 2025–2026, their third year in the Bachelor of Science in Computer Science program (ACS3) at San Beda University.

![Calculator showing a Pearson partial correlation result](screenshots/result.png)

## Features

- Partial or multiple correlation, using Pearson or rank correlation
- Custom column labels, so you choose which variables to compare
- Data table, plus a rank and squared-difference table for rank correlation
- Each coefficient shown to 2 decimal places (simple coefficients and final results are interpreted)
- Statistics written from scratch, as required by the course: no NumPy or SciPy (only `math` for square roots)

## Requirements

Python 3 and the packages listed in `requirements.txt`.

## Run

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000.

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

<img src="result.svg" alt="Sample result: r12 = 0.83, r13 = 0.30, r23 = 0.57, partial correlation r12.3 = 0.84, interpretation High Positive" width="100%">

## Limitations

- Works with exactly three variables.
- The layout is designed for a 1920px-wide screen.
- Values are typed in by hand, with no file upload.
