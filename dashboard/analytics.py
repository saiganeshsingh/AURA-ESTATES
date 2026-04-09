from django.db import connection
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# The data CSVs live in a "data" folder. Depending on how the repo is checked out,
# it may be placed at the project root (BASE_DIR/data) or under the inner
# `realestate_dashboard` package (BASE_DIR/realestate_dashboard/data).
# Try both locations to be more robust.
POSSIBLE_DATA_PATHS = [
    BASE_DIR / "data",
    BASE_DIR / "realestate_dashboard" / "data",
]


def _resolve_data_path() -> Path:
    for p in POSSIBLE_DATA_PATHS:
        if p.exists():
            return p
    raise FileNotFoundError(
        f"Could not find the data directory. Tried: {POSSIBLE_DATA_PATHS}"
    )


def load_data():
    # For backward compatibility, but now we use database
    # This can be removed if not needed
    pass


def market_summary():
    with connection.cursor() as cursor:
        # Total properties
        cursor.execute("SELECT COUNT(*) FROM dashboard_property")
        total_properties = cursor.fetchone()[0]

        # Average rent
        cursor.execute("SELECT AVG(rent) FROM dashboard_property")
        avg_rent = round(cursor.fetchone()[0] or 0, 2)

        # Average deposit
        cursor.execute("SELECT AVG(deposit) FROM dashboard_property")
        avg_deposit = round(cursor.fetchone()[0] or 0, 2)

        # Max rent
        cursor.execute("SELECT MAX(rent) FROM dashboard_property")
        max_rent = cursor.fetchone()[0] or 0

    return {
        "total_properties": total_properties,
        "avg_rent": avg_rent,
        "avg_deposit": avg_deposit,
        "max_rent": max_rent
    }


def get_avg_rent_by_locality():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality, ROUND(AVG(rent), 2) as avg_rent
            FROM dashboard_property
            GROUP BY locality
            ORDER BY avg_rent DESC
        """)
        return cursor.fetchall()


def get_premium_locality():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality, ROUND(AVG(rent), 2) as avg_rent
            FROM dashboard_property
            GROUP BY locality
            ORDER BY avg_rent DESC
            LIMIT 1
        """)
        result = cursor.fetchone()
        return result if result else ("N/A", 0)


def get_rent_per_sqft():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality, ROUND(AVG(rent * 1.0 / property_size), 2) as rent_per_sqft
            FROM dashboard_property
            GROUP BY locality
            ORDER BY rent_per_sqft DESC
        """)
        return cursor.fetchall()


def get_lowest_deposit_ratio():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality, ROUND(AVG(deposit * 1.0 / rent), 2) as deposit_ratio
            FROM dashboard_property
            GROUP BY locality
            ORDER BY deposit_ratio ASC
        """)
        return cursor.fetchall()


def get_top_expensive_properties(limit=10):
    with connection.cursor() as cursor:
        cursor.execute(f"""
            SELECT locality, rent, property_size, type
            FROM dashboard_property
            ORDER BY rent DESC
            LIMIT {limit}
        """)
        return cursor.fetchall()


def get_luxury_count():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality, COUNT(*) as luxury_count
            FROM dashboard_property
            WHERE gym = 1 AND swimming_pool = 1 AND lift = 1
            GROUP BY locality
            ORDER BY luxury_count DESC
        """)
        return cursor.fetchall()


def get_amenity_impact():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                ROUND(AVG(CASE WHEN gym = 1 THEN rent END), 2) as gym_avg,
                ROUND(AVG(CASE WHEN swimming_pool = 1 THEN rent END), 2) as pool_avg,
                ROUND(AVG(CASE WHEN lift = 1 THEN rent END), 2) as lift_avg,
                ROUND(AVG(CASE WHEN parking != 'NONE' THEN rent END), 2) as parking_avg
            FROM dashboard_property
        """)
        return cursor.fetchone()


def get_amenity_presence_by_locality():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality,
                COUNT(*) as total_properties,
                SUM(gym) as gym_count,
                SUM(swimming_pool) as pool_count,
                SUM(lift) as lift_count,
                COUNT(CASE WHEN parking != 'NONE' THEN 1 END) as parking_count
            FROM dashboard_property
            GROUP BY locality
            ORDER BY total_properties DESC
        """)
        return cursor.fetchall()


def get_locality_stats():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality,
                COUNT(*) as total_properties,
                ROUND(MIN(rent), 2) as min_rent,
                ROUND(MAX(rent), 2) as max_rent,
                ROUND(AVG(rent), 2) as avg_rent,
                ROUND(MIN(deposit), 2) as min_deposit,
                ROUND(MAX(deposit), 2) as max_deposit,
                ROUND(AVG(deposit), 2) as avg_deposit,
                ROUND(MIN(property_size), 2) as min_size,
                ROUND(MAX(property_size), 2) as max_size,
                ROUND(AVG(property_size), 2) as avg_size,
                MIN(floor) as min_floor,
                MAX(floor) as max_floor,
                ROUND(AVG(floor), 2) as avg_floor
            FROM dashboard_property
            GROUP BY locality
            ORDER BY avg_rent DESC
        """)
        return cursor.fetchall()


def get_property_type_distribution():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality, type, COUNT(*) as count
            FROM dashboard_property
            GROUP BY locality, type
            ORDER BY locality, count DESC
        """)
        return cursor.fetchall()


def get_amenity_impact_by_locality():
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT locality,
                ROUND(AVG(CASE WHEN gym = 1 THEN rent END), 2) as gym_avg,
                ROUND(AVG(CASE WHEN swimming_pool = 1 THEN rent END), 2) as pool_avg,
                ROUND(AVG(CASE WHEN lift = 1 THEN rent END), 2) as lift_avg,
                ROUND(AVG(CASE WHEN parking != 'NONE' THEN rent END), 2) as parking_avg
            FROM dashboard_property
            GROUP BY locality
            ORDER BY locality
        """)
        return cursor.fetchall()