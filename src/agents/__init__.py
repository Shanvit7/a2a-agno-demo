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


def get_agents():
    """Get both agents as Agno Agent objects for use with AgentOS.
    
    Returns:
        tuple: (hotel_agent, flight_agent) - Agno Agent instances
    """
    hotel_wrapper = HotelBookingAgent(agent_id="hotel-booking-agent")
    # Use flight-booking-agent to match what the client expects
    flight_wrapper = FlightSearchAgent(agent_id="flight-booking-agent")
    return hotel_wrapper.agent, flight_wrapper.agent


__all__ = ["HotelBookingAgent", "FlightSearchAgent", "get_agents"]
