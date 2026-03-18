# Simple Linear Regression

Author: dhruvbhadhotiya

This folder contains a simple linear regression model implemented from scratch and compared with scikit-learn.

## Files

- `LinearRegression.py`: custom `LinearRegressor` class with `fit` and `predict`.
- `Implimentation.ipynb`: notebook to generate data, train models, compare MSE, and plot predictions.

## Instructions

1. Open a terminal in the project root.
2. (Optional) Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install numpy matplotlib scikit-learn notebook
```

4. Move into this folder:

```bash
cd simple_linear_regression
```

5. Run the notebook:

```bash
jupyter notebook Implimentation.ipynb
```

6. Execute cells from top to bottom.

Expected results:
- learned coefficient and intercept values
- MSE comparison between sklearn model and custom model
- plot showing actual points and both regression lines
