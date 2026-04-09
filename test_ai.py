import os
import sys
import django
import joblib
import pandas as pd
from pathlib import Path

# Setup Django environment
sys.path.append(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'realestate_dashboard.settings')
django.setup()

def test_prediction():
    try:
        base_dir = Path(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard')
        model_dir = base_dir / 'realestate_dashboard' / 'ml_models'
        
        print(f"Loading files from {model_dir}...")
        model = joblib.load(model_dir / 'rent_prediction_model.joblib')
        encoders = joblib.load(model_dir / 'label_encoders.joblib')
        features = joblib.load(model_dir / 'features.joblib')
        
        print("Files loaded successfully.")
        
        input_dict = {
            'type': '2 BHK',
            'bathroom': 2,
            'floor': 2,
            'total_floor': 5.0,
            'furnishing': 'SEMI_FURNISHED',
            'gym': 1,
            'lease_type': 'FAMILY',
            'lift': 1,
            'locality': 'Whitefield',
            'parking': 'BOTH',
            'property_age': 5,
            'property_size': 1200,
            'swimming_pool': 1,
            'building_type': 'AP'
        }
        
        input_df = pd.DataFrame([input_dict], columns=features)
        
        categorical_cols = ['type', 'furnishing', 'lease_type', 'locality', 'parking', 'building_type']
        for col in categorical_cols:
            input_df[col] = input_df[col].astype(str)
            le = encoders[col]
            input_df[col] = input_df[col].apply(lambda x: x if x in le.classes_ else le.classes_[0])
            input_df[col] = le.transform(input_df[col])
            
        pred = model.predict(input_df)[0]
        print(f"Prediction: {pred}")
        return True
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_prediction()
