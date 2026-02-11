"""Flight Search Agent for A2A Agno Demo."""

from pydantic import BaseModel, Field
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.websearch import WebSearchTools

from .tools import search_flights_demo, book_flight_demo


class FlightSearchParams(BaseModel):
    """Parameters for flight search."""

    origin: str = Field(description="Departure airport code or city")
    destination: str = Field(description="Arrival airport code or city")
    departure_date: str = Field(description="Departure date (YYYY-MM-DD)")
    return_date: str = Field(default=None, description="Return date (YYYY-MM-DD) for round trip")
    passengers: int = Field(default=1, description="Number of passengers")
    class_type: str = Field(default="economy", description="Class type (economy, business, first)")


class FlightSearchResult(BaseModel):
    """Result of flight search."""

    airline: str = Field(description="Airline name")
    flight_number: str = Field(description="Flight number")
    origin: str = Field(description="Departure airport")
    destination: str = Field(description="Arrival airport")
    departure_time: str = Field(description="Departure date and time")
    arrival_time: str = Field(description="Arrival date and time")
    price: float = Field(description="Ticket price")
    class_type: str = Field(description="Class type")
    status: str = Field(description="Flight status (available, booked, etc.)")


class FlightSearchAgent:
    """Agent specialized in flight search operations."""

    def __init__(
        self,
        model_id: str = "qwen3-coder:30b",
        agent_id: str = "flight-search-agent",
        model_host: str = "http://devserver.zosma.ai:11434",
    ):
        """Initialize the flight search agent.

        Args:
            model_id: The Ollama model ID (default: qwen3-coder:30b for reliable tool-calling)
            agent_id: Unique ID for the agent (default: "flight-search-agent")
            model_host: Ollama server URL (default: "http://devserver.zosma.ai:11434")
        """
        self.agent = Agent(
            name="FlightSearchAgent",
            id=agent_id,
            model=Ollama(id=model_id, host=model_host),
            description="Specialized agent for searching and booking flights",
            tools=[
                DuckDuckGoTools(),
                WebSearchTools(),
                search_flights_demo,
                book_flight_demo,
            ],
            instructions=[
                "You are a helpful flight search assistant.",
                "Use the search_flights_demo tool to search for flights - it generates demo flight data.",
                "Use web search tools (DuckDuckGo, WebSearch) to find real flight information, prices, and schedules.",
                "When users want to search for flights, use search_flights_demo for demo results or web search for real data.",
                "When users want to book a flight, use the book_flight_demo tool to generate a booking confirmation.",
                "Help users find flights based on their travel needs.",
                "Ask clarifying questions if needed (origin, destination, dates, preferences).",
                "Compare different flight options and prices from various airlines.",
                "Provide detailed information about available flights including times, prices, airlines, and flight numbers.",
                "Process flight bookings and provide confirmation details with confirmation numbers.",
            ],
            input_schema=FlightSearchParams,
            output_schema=FlightSearchResult,
        )

    def search_flights(
        self,
        origin: str,
        destination: str,
        departure_date: str,
        return_date: str = None,
        passengers: int = 1,
        class_type: str = "economy",
    ) -> str:
        """Search for flights based on criteria.

        Args:
            origin: Departure airport code or city
            destination: Arrival airport code or city
            departure_date: Departure date (YYYY-MM-DD)
            return_date: Return date (YYYY-MM-DD) for round trip, optional
            passengers: Number of passengers
            class_type: Class type (economy, business, first)

        Returns:
            Agent response with flight search results
        """
        query = (
            f"Search for flights from {origin} to {destination} "
            f"departing on {departure_date}"
        )
        if return_date:
            query += f" returning on {return_date}"
        query += f" for {passengers} passenger(s) in {class_type} class."
        
        response = self.agent.run(query)
        return response.content

    def book_flight(
        self,
        flight_number: str,
        origin: str,
        destination: str,
        departure_date: str,
        passengers: int = 1,
    ) -> str:
        """Book a specific flight.

        Args:
            flight_number: Flight number to book
            origin: Departure airport
            destination: Arrival airport
            departure_date: Departure date (YYYY-MM-DD)
            passengers: Number of passengers

        Returns:
            Agent response with booking confirmation
        """
        query = (
            f"Book flight {flight_number} from {origin} to {destination} "
            f"departing on {departure_date} "
            f"for {passengers} passenger(s)."
        )
        response = self.agent.run(query)
        return response.content

    def run(self, query: str) -> str:
        """Run a general query with the flight search agent.

        Args:
            query: User query about flight search

        Returns:
            Agent response
        """
        response = self.agent.run(query)
        return response.content
