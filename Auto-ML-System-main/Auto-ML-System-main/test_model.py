import joblib

model_path = f'models/LinearRegression.pkl'

joblib.load(model_path)
print(type(joblib))