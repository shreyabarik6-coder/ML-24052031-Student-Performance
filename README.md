Student Performance Analysis

Project Overview

This Python program explores the UCI Student Performance dataset and creates visualizations to examine students' final grades and related factors.

Dataset

Source: UCI Machine Learning Repository

Dataset ID: 320

The program downloads the dataset using the ucimlrepo package.

The features and target data are combined into one Pandas DataFrame.

Data Preparation

The program performs the following preprocessing steps:

Removes duplicate rows.

Checks each column for missing values.

Fills missing values in categorical/text columns with the mode.

Fills missing values in numeric columns with the median.

Visualizations

The program generates six plots:

Distribution of Final Grades – Histogram and density curve for G3.

Study Time vs Final Grade – Box plot comparing studytime and G3.

Gender vs Final Grade – Box plot comparing sex and G3.

Absences vs Final Grade – Scatter plot of absences and G3.

Correlation Heatmap – Correlation matrix for numeric columns.

Previous Grade vs Final Grade – Scatter plot of G2 and G3.

Requirements

Install Python 3 and these packages:

pip install pandas seaborn matplotlib ucimlrepo

How to Run

Open a terminal in the folder containing student_performance.py.

Install the required packages using the command above.

Run:

python student_performance.py

An internet connection is required because the dataset is fetched from the UCI repository.

Output

The program displays six visualizations using Matplotlib. The current script displays the plots but does not save them as image files.

Libraries Used

pandas – data manipulation.

seaborn – statistical plots.

matplotlib – graph display.






linear Regression and Time Series Trend Analysis

Project Overview

This Python program demonstrates two applications of linear regression:

Simple linear regression using sample X and Y values.

Time series trend analysis using yearly sales data, including a forecast for 2024.

Part 1: Linear Regression

The program:

Uses the sample X values [1, 2, 3, 4, 5].

Uses the corresponding Y values [2, 2, 5, 4, 5].

Trains a LinearRegression model.

Prints the slope and intercept.

Plots the actual data points and the fitted regression line.

Saves the graph as linear_regression.png.

Part 2: Time Series Trend Analysis

The program:

Uses yearly sales data from 2019 to 2023.

Fits a linear regression model to the year and sales values.

Calculates the trend for the observed years.

Predicts sales for 2024.

Plots actual sales, the trend line, and the 2024 forecast.

Saves the graph as time_series.png.

The sales values are measured in crores, as indicated by the graph's Y-axis label.

Requirements

Install Python 3 and the required packages:

pip install numpy pandas matplotlib seaborn scikit-learn

How to Run

Open a terminal in the folder containing linear_regression_time_series.py.

Install the required packages using the command above.

Run:

python linear_regression_time_series.py

Output

The program prints:

The slope and intercept of the simple linear regression model.

The predicted sales for 2024.

It also displays and saves:

linear_regression.png – actual points and regression line.

time_series.png – actual sales, trend line, and 2024 forecast.

The graph image files are saved in the current working directory.

Libraries Used

numpy – numerical arrays.

pandas – imported for data handling.

matplotlib – plotting and saving graphs.

seaborn – plot style configuration.

scikit-learn – linear regression model.




**Multiple Linear Regression**

**Project Overview**

This project implements a Multiple Linear Regression model using a dataset stored in `dataset.csv`. It uses three independent variables (X1, X2, and X3) to predict the dependent variable (Y).

**How the Program Works**

1. Reads the dataset from `dataset.csv` using Pandas.
2. Selects X1, X2, and X3 as independent variables.
3. Selects Y as the dependent variable.
4. Trains a LinearRegression model using scikit-learn.
5. Predicts Y for the observations in the dataset.
6. Displays the intercept, individual coefficients, and the regression equation.
7. Evaluates the model using R-squared, Mean Squared Error (MSE), Root Mean Squared Error (RMSE), and Mean Absolute Error (MAE).
8. Prints actual values, predicted values, and residuals.
9. Creates an actual-versus-predicted scatter plot and saves it as `seaborn_actual_vs_predicted.png`.

**Dataset Format**

Keep a file named `dataset.csv` in the same folder as the Python script. It must contain these columns:

```csv
Y,X1,X2,X3
35,8.4,8,1
10,2,6.5,8.5
```

The example rows above illustrate the required column structure; include the complete dataset for your task.

**Requirements**

Install Python 3 and the required libraries:

`pip install pandas scikit-learn matplotlib seaborn`

**How to Run**

1. Place `multiple regression.py` and `dataset.csv` in the same directory.
2. Open a terminal in that directory.
3. Install the required packages.
4. Run:

`python "multiple regression.py"`

**Output**

The program prints:

- The intercept and coefficients for X1, X2, and X3.
- The multiple linear regression equation.
- R-squared, MSE, RMSE, and MAE scores.
- A table of actual values, predicted values, and residuals.

It also displays and saves the actual-versus-predicted graph as `seaborn_actual_vs_predicted.png`.

**Libraries Used**

- pandas – reads and handles the CSV dataset.
- scikit-learn – trains the multiple linear regression model and calculates evaluation metrics.
- math – calculates RMSE from MSE.
- matplotlib and seaborn – create the graph.



# Linear Regression Using Gradient Descent

## Project Overview

This project implements Simple Linear Regression using the Gradient Descent optimization algorithm in Python.

The model learns the best-fit line by iteratively updating the weights (w0 and w1) to minimize the cost function.

The program uses a small sample dataset and generates two visualizations to demonstrate how Gradient Descent works.

## Dataset

The program uses the following sample data:

- X values: [1, 2, 3]
- Y values: [3, 5, 7]

The learning rate (alpha) is set to 0.1, and the model runs for 50 iterations.

## How the Program Works

1. Imports NumPy and Matplotlib libraries.
2. Initializes the dataset with X and Y values.
3. Sets the learning rate to 0.1.
4. Initializes the weights w0 and w1 to zero.
5. Calculates predicted values using the linear regression equation.
6. Computes the error between actual and predicted values.
7. Calculates the cost using the Mean Squared Error-based cost function.
8. Computes gradients for both weights.
9. Updates the weights using Gradient Descent.
10. Repeats the process for 50 iterations.
11. Prints the final weights and cost.

## Gradient Descent Formula

The prediction equation is:

y_pred = w0 + w1 * x

The cost function is:

J(w0, w1) = (1/2m) * Σ(y_pred - y)²

The weights are updated using:

w0 = w0 - alpha * dw0

w1 = w1 - alpha * dw1

## Visualizations

The program generates two graphs:

1. **Cost vs Iterations** – Shows how the cost decreases over successive iterations, demonstrating the learning process of Gradient Descent.
2. **Linear Regression Line** – Displays the actual data points along with the fitted regression line.

## Requirements

Install Python 3 and the required libraries:

```bash
pip install numpy matplotlib
```

## How to Run

1. Save the Python code in a file named `gradient_descent.py`.
2. Open a terminal in the folder containing the Python file.
3. Install the required packages.
4. Run the program:

```bash
python gradient_descent.py
```

## Output

The program prints:

- Final value of w0.
- Final value of w1.
- Final cost after 50 iterations.

It also displays:

- Cost vs Iterations graph.
- Linear Regression graph with actual data points and the fitted regression line.

## Libraries Used

- **NumPy** – Used for numerical calculations and array operations.
- **Matplotlib** – Used for plotting and displaying graphs.

## Conclusion

This project demonstrates how Simple Linear Regression can be implemented from scratch using Gradient Descent. It helps understand how a model learns its parameters by minimizing the cost function through repeated weight updates.
