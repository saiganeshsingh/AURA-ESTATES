# AURA-ESTATES

Django rental analytics dashboard for Bangalore with ML rent prediction, locality insights, amenity analytics, and executive market intelligence.

## Project Overview

Realestate Dashboard is a Django-based rental analytics and prediction platform focused on the Bangalore real estate market. It combines public-facing property search and rent forecast features with a secure admin analytics dashboard for market intelligence, locality insights, amenity coverage, and rent distribution.

## Key Features

- **Executive rental analytics dashboard**: Total listings, average rent, deposit ratios, and peak rent metrics.
- **Locality-level analysis**: Rent distribution, rent per square foot, luxury inventory, and security burden analysis.
- **Amenity coverage matrix**: Searchable market insights hub.
- **Public property platform**: Search, listing, and rent prediction pages.
- **Machine learning-based rent prediction**: Using pre-trained models in `realestate_dashboard/ml_models/`.
- **Modern UI**: Built with Django, Bootstrap, and dynamic analytics visuals.

## Repository Structure

- `manage.py` — Django command line utility
- `dashboard/` — Application logic, views, models, analytics, and templates
- `realestate_dashboard/` — Project configuration, settings, URL routes, and static/data assets
- `realestate_dashboard/data/` — Locality datasets and batch SQL files
- `realestate_dashboard/ml_models/` — Model artifacts used for rent prediction
- `db.sqlite3` — Local development database
- `.gitignore` — Recommended ignores for Python/Django projects

## Setup Instructions

1. Clone the repository:
```bash
git clone https://github.com/saiganeshsingh/AURA-ESTATES.git
cd AURA-ESTATES
```

2. Create and activate a virtual environment:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:
```powershell
pip install -r requirements.txt
```

4. Apply migrations:
```powershell
python manage.py migrate
```

5. Run the development server:
```powershell
python manage.py runserver
```

6. Open the application:
`http://127.0.0.1:8000/`

## Notes
- The project uses `db.sqlite3` for local data storage.
- Model files in `realestate_dashboard/ml_models/` include pre-trained rent prediction models.
- Data files in `realestate_dashboard/data/` include locality-specific CSV datasets.
