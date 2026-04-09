from django.core.management.base import BaseCommand
from dashboard.models import Property
import pandas as pd
from pathlib import Path
import os

class Command(BaseCommand):
    help = 'Load property data from CSV files into the database'

    def handle(self, *args, **options):
        BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
        data_path = BASE_DIR / "realestate_dashboard" / "data"

        if not data_path.exists():
            self.stdout.write(self.style.ERROR(f'Data path {data_path} does not exist'))
            return

        for file in os.listdir(data_path):
            if file.endswith('.csv'):
                file_path = data_path / file
                self.stdout.write(f'Loading {file_path}')
                df = pd.read_csv(file_path)
                for _, row in df.iterrows():
                    Property.objects.get_or_create(
                        property_id=row['property_id'],
                        defaults={
                            'type': row['type'],
                            'activation_date': pd.to_datetime(row['activation_date']),
                            'bathroom': row['bathroom'],
                            'floor': row['floor'],
                            'total_floor': row.get('total_floor', None),
                            'furnishing': row['furnishing'],
                            'gym': bool(row['gym']),
                            'latitude': row['latitude'],
                            'longitude': row['longitude'],
                            'lease_type': row['lease_type'],
                            'lift': bool(row['lift']),
                            'locality': row['locality'],
                            'parking': row['parking'],
                            'property_age': row['property_age'],
                            'property_size': row['property_size'],
                            'swimming_pool': bool(row['swimming_pool']),
                            'pin_code': row.get('pin_code', None),
                            'rent': row['rent'],
                            'deposit': row['deposit'],
                            'building_type': row.get('building_type', ''),
                        }
                    )
        self.stdout.write(self.style.SUCCESS('Data loaded successfully'))