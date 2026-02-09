"""Agents module for A2A Agno Demo.

This module contains specialized agents for hotel booking and flight searching.
Both agents use:
- Web search tools (DuckDuckGo, WebSearch) for real-time information
- Custom demo tools for generating mock search results and bookings

Search happens via tools:
1. Web search tools query the internet for real hotel/flight data
2. Demo tools generate realistic mock data for testing
3. Agents automatically choose which tool to use based on the query
"""

from .hotel_booking_agent import HotelBookingAgent
from .flight_search_agent import FlightSearchAgent

__all__ = ["HotelBookingAgent", "FlightSearchAgent"]
