import os
import sys
import django
from django.test import RequestFactory
from pathlib import Path

# Setup Django environment
sys.path.append(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'realestate_dashboard.settings')
django.setup()

from dashboard.views import predict_rent, lifestyle_match

def test_views():
    factory = RequestFactory()
    
    print("Testing predict_rent POST...")
    data = {
        'type': 'BHK2',
        'bathroom': '2',
        'floor': '2',
        'total_floor': '5',
        'furnishing': 'SEMI_FURNISHED',
        'gym': 'on',
        'lease_type': 'FAMILY',
        'lift': 'on',
        'locality': 'Whitefield',
        'parking': 'BOTH',
        'property_age': '5',
        'property_size': '1200',
        'swimming_pool': 'on',
        'building_type': 'AP'
    }
    request = factory.post('/predict/', data)
    try:
        response = predict_rent(request)
        print(f"predict_rent status code: {response.status_code}")
        # Check if 'prediction' is in context
        if hasattr(response, 'context_data'):
            print(f"Prediction result: {response.context_data.get('prediction')}")
            print(f"Error result: {response.context_data.get('error')}")
    except Exception as e:
        print(f"predict_rent failed: {e}")
        import traceback
        traceback.print_exc()

    print("\nTesting lifestyle_match POST...")
    data_match = {
        'vibe': 'it_hub',
        'tenant': 'FAMILY',
        'budget': '25000'
    }
    request_match = factory.post('/match/', data_match)
    try:
        response_match = lifestyle_match(request_match)
        print(f"lifestyle_match status code: {response_match.status_code}")
    except Exception as e:
        print(f"lifestyle_match failed: {e}")

if __name__ == "__main__":
    test_views()
