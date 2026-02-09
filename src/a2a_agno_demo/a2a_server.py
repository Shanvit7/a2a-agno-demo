"""A2A Server setup for exposing agents via A2A protocol."""

import sys
from pathlib import Path

# Add src directory to path for imports
src_path = Path(__file__).parent.parent
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

from agno.os import AgentOS
from agno.os.interfaces.a2a import A2A

# Import agents after path is set
try:
    from agents import get_agents
except ImportError:
    # Fallback if import fails
    import importlib.util
    spec = importlib.util.spec_from_file_location("agents", src_path / "agents" / "__init__.py")
    agents_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(agents_module)
    get_agents = agents_module.get_agents


def create_agent_os():
    """Create and configure AgentOS with A2A interface.
    
    Returns:
        AgentOS instance configured with hotel and flight agents exposed via A2A
    """
    # Get the Agno Agent objects
    hotel_agent, flight_agent = get_agents()
    
    # Initialize the A2A interface with both agents
    a2a = A2A(agents=[hotel_agent, flight_agent])
    
    # Create AgentOS with A2A interface
    agent_os = AgentOS(
        agents=[hotel_agent, flight_agent],
        interfaces=[a2a],
    )
    
    return agent_os


def get_app():
    """Get the FastAPI app from AgentOS.
    
    Returns:
        FastAPI application instance
    """
    agent_os = create_agent_os()
    return agent_os.get_app()


# Create app instance at module level for import string
app = get_app()


if __name__ == "__main__":
    """Run the A2A server."""
    print("Starting A2A Server...")
    print("\nAvailable agents:")
    print("  - Hotel Booking Agent: /a2a/agents/hotel-booking-agent/")
    print("  - Flight Search Agent: /a2a/agents/flight-search-agent/")
    print("\nA2A Endpoints:")
    print("  - Agent Card: /a2a/agents/{id}/.well-known/agent-card.json")
    print("  - Send Message: /a2a/agents/{id}/v1/message:send")
    print("  - Stream Message: /a2a/agents/{id}/v1/message:stream")
    print("\nServer starting on http://localhost:7003")
    
    # Use import string for reload to work properly
    import uvicorn
    uvicorn.run("a2a_agno_demo.a2a_server:app", host="0.0.0.0", port=7003, reload=True)
