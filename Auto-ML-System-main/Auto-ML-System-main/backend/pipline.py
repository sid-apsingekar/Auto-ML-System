import pandas as pd
import joblib
import os
from pandas.api.types import is_object_dtype, is_numeric_dtype
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_squared_error, f1_score
from sklearn.preprocessing import OneHotEncoder,StandardScaler
def run_pipline(df,target_column):

    df = clean_data(df)

    df = encoding_features(df,target_column)

    problem_type = detect_problem_type(df,target_column)

    df = scaling_features(df,target_column)
    
    x_train, x_test, y_train, y_test = Split(df,target_column)
    best_model_name, best_score, evaluation_metrix, results, model_path  = model_training(x_train, x_test, y_train, y_test,problem_type)
    return ({
        'status' : 'success',
        'problem_type' : problem_type,
        'best_model': best_model_name,
        'evaluation_metric': evaluation_metrix,
        'score':best_score,
        'model_saved_at':model_path
    })

def clean_data(df):
    df=df.drop_duplicates()

    for col in df.columns:
        if df[col].isnull().any():
            if pd.api.types.is_numeric_dtype(df[col]):
                df[col]=df[col].fillna(df[col].median())
            else:
                df[col]=df[col].fillna(df[col].mode()[0])
    return df

def detect_problem_type(df, target_column):
    count =  df[target_column].nunique()
    if df[target_column].dtype == 'object':
        return "classification"
    elif count <=5:
        return "classification"
    else:
        return "regression"

def encoding_features(df, target_column):
    object_cols = df.select_dtypes(include=['object', 'category']).columns
    object_cols = [col for col in object_cols if col != target_column]
    if len(object_cols) == 0:
        return df
    df = pd.get_dummies(df, columns=object_cols, drop_first=True)

    return df


def scaling_features(df, target_column):
    scaler = StandardScaler()
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    numeric_cols = [col for col in numeric_cols if col != target_column]
    if len(numeric_cols) == 0:
        return df
    scaled_values = scaler.fit_transform(df[numeric_cols])
    scaled_df = pd.DataFrame(
        scaled_values,
        columns=numeric_cols,
        index=df.index
    )
    df[numeric_cols] = scaled_df
    return df



def Split(df,target_column):
    x = df.drop(target_column, axis=1)
    y = df[target_column]
    x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)
    return x_train, x_test, y_train, y_test

def model_training(x_train,x_test,y_train,y_test,problem_type):
    results = dict()
    best_model = None
    best_model_name = None
    best_score = -1 if problem_type == 'classification' else float('inf')
    if problem_type == 'classification':
        models = {
            'LogisticRegression':LogisticRegression(max_iter=200),
             'RandomForestClassifier': RandomForestClassifier(n_estimators = 200, random_state = 42)
        }
        evaluation_metrix = 'f1_score'
        for model_name, model in models.items():
            model.fit(x_train,y_train)
            y_pred = model.predict(x_test)
            score = f1_score(y_test,y_pred)

            results[model_name] = float(score)
            if score > best_score:
                best_score = score
                best_model_name = model_name
                best_model = model
    else: 
        models = {'LinearRegression':LinearRegression(),
                  'RandomForestRegressor':RandomForestRegressor(n_estimators=200, random_state=42) 
                  }
        evaluation_metrix = 'rmse'
        for model_name, model in models.items():
            model.fit(x_train,y_train)
            y_pred = model.predict(x_test)
            score = mean_squared_error(y_test,y_pred)
            results[model_name] = float(score)
            if score < best_score:
                best_score = score
                best_model_name = model_name
                best_model = model
    os.makedirs('models', exist_ok = True)
    model_path = f'models/{best_model_name}.pkl'
    joblib.dump(best_model, model_path)
    return best_model_name, float(best_score), evaluation_metrix, results, model_path