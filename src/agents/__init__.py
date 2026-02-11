"""Agents module for A2A Agno Demo.

This module contains specialized agents for hotel booking and flight searching.
Both agents use:
- Web search tools (DuckDuckGo, WebSearch) for real-time information
- Custom demo tools for generating mock search results and bookings

Search happens via tools:
1. Web search tools query the internet for real hotel/flight data
2. Demo tools generate realistic mock data for testing
3. Agents automatically choose which tool to use based on the query

Model selection: Use AGENT_MODEL_ID and AGENT_MODEL_HOST env vars to override.
Default model is qwen3-coder:30b (better tool-calling than gpt-oss:20b).
"""

import os

from .hotel_booking_agent import HotelBookingAgent
from .flight_search_agent import FlightSearchAgent

DEFAULT_MODEL_ID = os.getenv("AGENT_MODEL_ID", "qwen3-coder:30b")
DEFAULT_MODEL_HOST = os.getenv("AGENT_MODEL_HOST", "http://devserver.zosma.ai:11434")


def get_agents():
    """Get both agents as Agno Agent objects for use with AgentOS.

    Returns:
        tuple: (hotel_agent, flight_agent) - Agno Agent instances
    """
    hotel_wrapper = HotelBookingAgent(
        agent_id="hotel-booking-agent",
        model_id=DEFAULT_MODEL_ID,
        model_host=DEFAULT_MODEL_HOST,
    )
    flight_wrapper = FlightSearchAgent(
        agent_id="flight-booking-agent",
        model_id=DEFAULT_MODEL_ID,
        model_host=DEFAULT_MODEL_HOST,
    )
    return hotel_wrapper.agent, flight_wrapper.agent


__all__ = ["HotelBookingAgent", "FlightSearchAgent", "get_agents"]
