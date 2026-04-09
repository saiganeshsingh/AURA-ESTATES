import os

predict_view = '''
def predict_rent(request):
    import joblib
    import pandas as pd
    from pathlib import Path
    from django.shortcuts import render
    
    predict_val = None
    error_msg = None
    
    if request.method == 'POST':
        try:
            base_dir = Path(__file__).resolve().parent.parent
            model_dir = base_dir / 'realestate_dashboard' / 'ml_models'
            
            model = joblib.load(model_dir / 'rent_prediction_model.joblib')
            encoders = joblib.load(model_dir / 'label_encoders.joblib')
            features = joblib.load(model_dir / 'features.joblib')
            
            data = request.POST
            
            input_dict = {
                'type': data.get('type', ''),
                'bathroom': int(data.get('bathroom', 1)),
                'floor': int(data.get('floor', 0)),
                'total_floor': float(data.get('total_floor') or 0),
                'furnishing': data.get('furnishing', ''),
                'gym': 1 if data.get('gym') == 'on' else 0,
                'lease_type': data.get('lease_type', ''),
                'lift': 1 if data.get('lift') == 'on' else 0,
                'locality': data.get('locality', ''),
                'parking': data.get('parking', ''),
                'property_age': int(data.get('property_age', 0)),
                'property_size': int(data.get('property_size', 1000)),
                'swimming_pool': 1 if data.get('swimming_pool') == 'on' else 0,
                'building_type': data.get('building_type', 'AP')
            }
            
            input_df = pd.DataFrame([input_dict], columns=features)
            
            categorical_cols = ['type', 'furnishing', 'lease_type', 'locality', 'parking', 'building_type']
            for col in categorical_cols:
                input_df[col] = input_df[col].astype(str)
                le = encoders[col]
                # Map to seen classes or use the very first class as fallback
                input_df[col] = input_df[col].apply(lambda x: x if x in le.classes_ else le.classes_[0])
                input_df[col] = le.transform(input_df[col])
                
            pred = model.predict(input_df)[0]
            predict_val = f"{pred:,.0f}"
        except Exception as e:
            error_msg = f"Error calculating prediction: {str(e)}"
            
    return render(request, 'dashboard/predict.html', {'prediction': predict_val, 'error': error_msg})
'''

with open(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard\dashboard\views.py', 'a', encoding='utf-8') as f:
    f.write(predict_view)
