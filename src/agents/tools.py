"""Custom tools for hotel and flight search agents."""

import random
import string
from datetime import datetime, timedelta
from typing import List, Dict, Any


def generate_confirmation_number() -> str:
    """Generate a random confirmation number."""
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=8))


def search_hotels_demo(
    location: str,
    check_in: str,
    check_out: str,
    guests: int = 1,
    rooms: int = 1,
) -> List[Dict[str, Any]]:
    """Demo hotel search function - generates mock hotel data.
    
    In a real implementation, this would call a hotel booking API.
    For demo purposes, this generates realistic mock data.
    
    Args:
        location: City or location for hotel search
        check_in: Check-in date (YYYY-MM-DD)
        check_out: Check-out date (YYYY-MM-DD)
        guests: Number of guests
        rooms: Number of rooms
        
    Returns:
        List of hotel dictionaries with search results
    """
    # Calculate number of nights
    check_in_date = datetime.strptime(check_in, "%Y-%m-%d")
    check_out_date = datetime.strptime(check_out, "%Y-%m-%d")
    nights = (check_out_date - check_in_date).days
    
    # Mock hotel data
    hotel_names = [
        f"Grand {location.title()} Hotel",
        f"{location.title()} Plaza Hotel",
        f"Luxury {location.title()} Resort",
        f"Downtown {location.title()} Inn",
        f"{location.title()} Central Hotel",
        f"Riverside {location.title()} Hotel",
        f"{location.title()} Garden Suites",
    ]
    
    hotels = []
    for i, name in enumerate(hotel_names[:5]):  # Return top 5 results
        base_price = random.randint(80, 300)
        total_price = base_price * nights * rooms
        
        hotels.append({
            "hotel_name": name,
            "location": location,
            "check_in": check_in,
            "check_out": check_out,
            "guests": guests,
            "rooms": rooms,
            "nights": nights,
            "price_per_night": base_price,
            "total_price": total_price,
            "rating": round(random.uniform(3.5, 5.0), 1),
            "amenities": random.sample(
                ["WiFi", "Pool", "Gym", "Spa", "Restaurant", "Parking", "Airport Shuttle"],
                k=random.randint(3, 5)
            ),
            "available": True,
        })
    
    return hotels


def search_flights_demo(
    origin: str,
    destination: str,
    departure_date: str,
    return_date: str = None,
    passengers: int = 1,
    class_type: str = "economy",
) -> List[Dict[str, Any]]:
    """Demo flight search function - generates mock flight data.
    
    In a real implementation, this would call a flight booking API.
    For demo purposes, this generates realistic mock data.
    
    Args:
        origin: Departure airport code or city
        destination: Arrival airport code or city
        departure_date: Departure date (YYYY-MM-DD)
        return_date: Return date (YYYY-MM-DD) for round trip, optional
        passengers: Number of passengers
        class_type: Class type (economy, business, first)
        
    Returns:
        List of flight dictionaries with search results
    """
    airlines = ["American Airlines", "Delta", "United", "Southwest", "JetBlue"]
    flight_numbers = [f"{airline[:2].upper()}{random.randint(100, 9999)}" for airline in airlines]
    
    # Base prices by class
    class_multipliers = {
        "economy": 1.0,
        "business": 2.5,
        "first": 5.0,
    }
    multiplier = class_multipliers.get(class_type.lower(), 1.0)
    base_price = random.randint(200, 800) * multiplier
    
    flights = []
    for i, airline in enumerate(airlines[:5]):  # Return top 5 results
        # Generate departure and arrival times
        departure_hour = random.randint(6, 22)
        departure_minute = random.choice([0, 15, 30, 45])
        flight_duration_hours = random.randint(2, 8)
        flight_duration_minutes = random.choice([0, 15, 30, 45])
        
        departure_time = f"{departure_date} {departure_hour:02d}:{departure_minute:02d}"
        
        arrival_hour = (departure_hour + flight_duration_hours) % 24
        arrival_minute = (departure_minute + flight_duration_minutes) % 60
        arrival_date = departure_date  # Same day for simplicity
        if arrival_hour < departure_hour:
            arrival_date = (datetime.strptime(departure_date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
        
        arrival_time = f"{arrival_date} {arrival_hour:02d}:{arrival_minute:02d}"
        
        flights.append({
            "airline": airline,
            "flight_number": flight_numbers[i],
            "origin": origin,
            "destination": destination,
            "departure_time": departure_time,
            "arrival_time": arrival_time,
            "duration": f"{flight_duration_hours}h {flight_duration_minutes}m",
            "price": base_price * passengers + random.randint(-50, 100),
            "class_type": class_type,
            "available_seats": random.randint(5, 50),
            "stops": random.choice(["Non-stop", "1 stop", "2 stops"]),
        })
        
        # Add return flight if round trip
        if return_date:
            return_flight = flights[-1].copy()
            return_flight["origin"] = destination
            return_flight["destination"] = origin
            return_flight["departure_time"] = f"{return_date} {departure_hour:02d}:{departure_minute:02d}"
            return_flight["flight_number"] = f"{airline[:2].upper()}{random.randint(100, 9999)}"
            flights.append(return_flight)
    
    return flights


def book_hotel_demo(
    hotel_name: str,
    location: str,
    check_in: str,
    check_out: str,
    guests: int = 1,
) -> Dict[str, Any]:
    """Demo hotel booking function - generates mock booking confirmation.
    
    Args:
        hotel_name: Name of the hotel to book
        location: Hotel location
        check_in: Check-in date (YYYY-MM-DD)
        check_out: Check-out date (YYYY-MM-DD)
        guests: Number of guests
        
    Returns:
        Booking confirmation dictionary
    """
    check_in_date = datetime.strptime(check_in, "%Y-%m-%d")
    check_out_date = datetime.strptime(check_out, "%Y-%m-%d")
    nights = (check_out_date - check_in_date).days
    
    base_price = random.randint(100, 300)
    total_price = base_price * nights
    
    return {
        "hotel_name": hotel_name,
        "location": location,
        "check_in": check_in,
        "check_out": check_out,
        "guests": guests,
        "total_price": total_price,
        "confirmation_number": generate_confirmation_number(),
        "status": "confirmed",
        "booking_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def book_flight_demo(
    flight_number: str,
    origin: str,
    destination: str,
    departure_date: str,
    passengers: int = 1,
) -> Dict[str, Any]:
    """Demo flight booking function - generates mock booking confirmation.
    
    Args:
        flight_number: Flight number to book
        origin: Departure airport
        destination: Arrival airport
        departure_date: Departure date (YYYY-MM-DD)
        passengers: Number of passengers
        
    Returns:
        Booking confirmation dictionary
    """
    base_price = random.randint(300, 900)
    total_price = base_price * passengers
    
    return {
        "flight_number": flight_number,
        "airline": flight_number[:2],  # Extract airline code
        "origin": origin,
        "destination": destination,
        "departure_date": departure_date,
        "passengers": passengers,
        "total_price": total_price,
        "confirmation_number": generate_confirmation_number(),
        "status": "confirmed",
        "booking_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
