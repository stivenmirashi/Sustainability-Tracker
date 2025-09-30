from app.database import SessionLocal
from app import models

EMISSION_FACTORS = {
    "car": 0.21,
    "bus": 0.08,
    "train": 0.05,
    "bike": 0.0
}

def calculate_emissions(transportation_mode: str, distance: float, unit = "km"):
    if unit == "mi":
        distance_km = distance * 1.60934
    else:
        distance_km = distance

    factor = EMISSION_FACTORS.get(transportation_mode.lower(), 0.1)
    return round(factor * distance_km, 2)

def log_activity(transportation_mode: str, details: str, emissions: float):
    db = SessionLocal()
    activity = models.TransportationMode(
        transportation_mode = transportation_mode,
        details = details,
        emissions = emissions
    )
    db.add(activity)
    db.commit()
    db.refresh(activity)
    db.close()
    return activity

def get_all_activities():
    db = SessionLocal()
    activities = db.query(models.TransportationMode).all()
    db.close()
    return activities