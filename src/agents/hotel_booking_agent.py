"""Hotel Booking Agent for A2A Agno Demo."""

from pydantic import BaseModel, Field
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.websearch import WebSearchTools

from .tools import search_hotels_demo, book_hotel_demo


class HotelSearchParams(BaseModel):
    """Parameters for hotel search."""

    location: str = Field(description="City or location for hotel search")
    check_in: str = Field(description="Check-in date (YYYY-MM-DD)")
    check_out: str = Field(description="Check-out date (YYYY-MM-DD)")
    guests: int = Field(default=1, description="Number of guests")
    rooms: int = Field(default=1, description="Number of rooms")


class HotelBookingResult(BaseModel):
    """Result of hotel booking."""

    hotel_name: str = Field(description="Name of the booked hotel")
    location: str = Field(description="Hotel location")
    check_in: str = Field(description="Check-in date")
    check_out: str = Field(description="Check-out date")
    total_price: float = Field(description="Total price for the stay")
    confirmation_number: str = Field(description="Booking confirmation number")
    status: str = Field(description="Booking status (confirmed, pending, etc.)")


class HotelBookingAgent:
    """Agent specialized in hotel booking operations."""

    def __init__(
        self,
        model_id: str = "qwen3-coder:30b",
        agent_id: str = "hotel-booking-agent",
        model_host: str = "http://devserver.zosma.ai:11434",
    ):
        """Initialize the hotel booking agent.

        Args:
            model_id: The Ollama model ID (default: qwen3-coder:30b for reliable tool-calling)
            agent_id: Unique ID for the agent (default: "hotel-booking-agent")
            model_host: Ollama server URL (default: "http://devserver.zosma.ai:11434")
        """
        self.agent = Agent(
            name="HotelBookingAgent",
            id=agent_id,
            model=Ollama(id=model_id, host=model_host),
            description="Specialized agent for searching and booking hotels",
            tools=[
                DuckDuckGoTools(),
                WebSearchTools(),
                search_hotels_demo,
                book_hotel_demo,
            ],
            instructions=[
                "You are a helpful hotel booking assistant.",
                "Use the search_hotels_demo tool to search for hotels - it generates demo hotel data.",
                "Use web search tools (DuckDuckGo, WebSearch) to find real hotel information, prices, and availability.",
                "When users want to search for hotels, use search_hotels_demo for demo results or web search for real data.",
                "When users want to book a hotel, use the book_hotel_demo tool to generate a booking confirmation.",
                "Help users find and book hotels based on their preferences.",
                "Ask clarifying questions if needed (location, dates, budget, amenities).",
                "Provide detailed information about available hotels including prices, ratings, and amenities.",
                "Process bookings and provide confirmation details with confirmation numbers.",
            ],
            input_schema=HotelSearchParams,
            output_schema=HotelBookingResult,
        )

    def search_hotels(
        self,
        location: str,
        check_in: str,
        check_out: str,
        guests: int = 1,
        rooms: int = 1,
    ) -> str:
        """Search for hotels based on criteria.

        Args:
            location: City or location for hotel search
            check_in: Check-in date (YYYY-MM-DD)
            check_out: Check-out date (YYYY-MM-DD)
            guests: Number of guests
            rooms: Number of rooms

        Returns:
            Agent response with hotel search results
        """
        query = (
            f"Search for hotels in {location} "
            f"from {check_in} to {check_out} "
            f"for {guests} guest(s) in {rooms} room(s)."
        )
        response = self.agent.run(query)
        return response.content

    def book_hotel(
        self,
        hotel_name: str,
        location: str,
        check_in: str,
        check_out: str,
        guests: int = 1,
    ) -> str:
        """Book a specific hotel.

        Args:
            hotel_name: Name of the hotel to book
            location: Hotel location
            check_in: Check-in date (YYYY-MM-DD)
            check_out: Check-out date (YYYY-MM-DD)
            guests: Number of guests

        Returns:
            Agent response with booking confirmation
        """
        query = (
            f"Book {hotel_name} in {location} "
            f"from {check_in} to {check_out} "
            f"for {guests} guest(s)."
        )
        response = self.agent.run(query)
        return response.content

    def run(self, query: str) -> str:
        """Run a general query with the hotel booking agent.

        Args:
            query: User query about hotel booking

        Returns:
            Agent response
        """
        response = self.agent.run(query)
        return response.content
