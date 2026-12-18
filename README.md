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
