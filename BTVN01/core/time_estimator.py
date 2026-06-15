from datetime import datetime, timedelta


def predict_eta(departure_str, distance_km, speed=60):
    """Dự đoán thời gian đến nơi dựa trên thời gian khởi hành và quãng đường."""
    departure = datetime.fromisoformat(departure_str)
    travel_hours = distance_km / speed
    travel_seconds = round(travel_hours * 3600)
    arrival = departure + timedelta(seconds=travel_seconds)
    return arrival
