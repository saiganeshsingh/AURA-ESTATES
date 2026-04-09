import os
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score

def train_and_save_model():
    print("Loading data...")
    base_dir = Path(__file__).resolve().parent
    data_dir = base_dir / "realestate_dashboard" / "data"
    
    csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
    
    df_list = []
    for file in csv_files:
        df = pd.read_csv(data_dir / file)
        df_list.append(df)
        
    data = pd.concat(df_list, ignore_index=True)
    
    # We want to predict 'rent'
    # Select features
    features = [
        'type', 'bathroom', 'floor', 'total_floor', 'furnishing', 
        'gym', 'lease_type', 'lift', 'locality', 'parking', 
        'property_age', 'property_size', 'swimming_pool', 'building_type'
    ]
    
    # Drop rows with missing values in critical columns
    data = data.dropna(subset=features + ['rent'])
    
    # Prepare X and y
    X = data[features].copy()
    y = data['rent']
    
    # Label Encoders for categorical features
    categorical_cols = ['type', 'furnishing', 'lease_type', 'locality', 'parking', 'building_type']
    encoders = {}
    
    for col in categorical_cols:
        le = LabelEncoder()
        # Handle unseen labels by converting to string
        X[col] = X[col].astype(str)
        le.fit(X[col])
        X[col] = le.transform(X[col])
        encoders[col] = le
        
    # Convert bools to int if needed
    for col in ['gym', 'lift', 'swimming_pool']:
        X[col] = X[col].astype(int)
        
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest Regressor...")
    model = RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Evaluate
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    print(f"Model trained successfully!")
    print(f"Mean Absolute Error: ₹{mae:,.2f}")
    print(f"R2 Score: {r2:.4f}")
    
    # Save model and encoders
    model_dir = base_dir / "realestate_dashboard" / "ml_models"
    os.makedirs(model_dir, exist_ok=True)
    
    joblib.dump(model, model_dir / 'rent_prediction_model.joblib')
    joblib.dump(encoders, model_dir / 'label_encoders.joblib')
    joblib.dump(features, model_dir / 'features.joblib')
    print(f"Model and encoders saved to {model_dir}")

if __name__ == "__main__":
    train_and_save_model()
