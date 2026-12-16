import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# CLEAR CONSOLE CODE
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# Convert dataset into dataframe -> Basically in table format
clear_console()
df = pd.read_csv('https://raw.githubusercontent.com/dataprofessor/data/refs/heads/master/BostonHousing.csv')

# Get our Y variable / target / variable to predict column, which is median house prices
# For our x values, use all factors except our target column, so drop that column: axis 1 = column, 0 = row
y = df['medv'] 
X = df.drop('medv', axis=1)

# Split our dataset into training and testing, creates 4 new variables
# test_size = 0.2, 80 percent for training, and 20 percent for testing
# random state makes sure that we use the same data each time
# X is usually capital because -> it is a matrix
# y is usually lowercase because -> it is a simple vector
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=100)

# Creating model using a linear regression
lr = LinearRegression()
lr.fit(X_train, y_train)
LinearRegression()

# Using model to predict:
y_lr_train_pred = lr.predict(X_train)
y_lr_test_pred = lr.predict(X_test)

# Compare predicted with actual, using mean error, and r2 score
lr_train_mse = mean_squared_error(y_train, y_lr_train_pred)
lr_train_r2 = r2_score(y_train, y_lr_train_pred)

lr_test_mse = mean_squared_error(y_test, y_lr_test_pred)
lr_test_r2 = r2_score(y_test, y_lr_test_pred)

# Create a new DataFrame or table to summarize and evaluate model performance.
# MSE describes the average error between actual and predicted values.
# Since Linear regression is limited to straight lines, it usually underfits complex patterns.
# R² measures how much of the variance in the target is explained by the features:
#   - Train R² > Test R² → overfitting
#   - Both high → model is generalizing, learning
#   - Both near 0 → no relationship
results = pd.DataFrame({
    "Dataset": ["Train", "Test"],
    "Mean Squared Error": [lr_train_mse, lr_test_mse],
    "R2 Score": [lr_train_r2, lr_test_r2]
})
print(results)

















