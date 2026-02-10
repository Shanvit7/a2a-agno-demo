"""A2A Server setup for exposing agents via A2A protocol.

Uses the explicit A2A interface from Agno as per:
https://docs.agno.com/agent-os/interfaces/a2a/introduction
"""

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


# Get the Agno Agent objects
hotel_agent, flight_agent = get_agents()

# Verify agent IDs are set - they must have IDs for A2A
if not hotel_agent.id:
    raise ValueError("Hotel agent must have an ID for A2A")
if not flight_agent.id:
    raise ValueError("Flight agent must have an ID for A2A")

# Initialize the A2A interface explicitly with agents to expose (per Agno docs)
a2a = A2A(agents=[hotel_agent, flight_agent])

# Create AgentOS with explicit A2A interface
agent_os = AgentOS(
    agents=[hotel_agent, flight_agent],
    interfaces=[a2a],
)

# Get the FastAPI app
app = agent_os.get_app()


if __name__ == "__main__":
    """Run the A2A server."""
    print("Starting A2A Server...")
    print(f"\nAgent IDs verified:")
    print(f"  - Hotel Booking Agent ID: {hotel_agent.id}")
    print(f"  - Flight Booking Agent ID: {flight_agent.id}")
    print("\nA2A Endpoints:")
    print("  - Agent Card: /a2a/agents/{id}/.well-known/agent-card.json")
    print("  - Send Message: /a2a/agents/{id}/v1/message:send")
    print("  - Stream Message: /a2a/agents/{id}/v1/message:stream")
    print("\nServer starting on http://localhost:7003")
    
    # Use AgentOS serve method as per Agno docs
    agent_os.serve(app="a2a_agno_demo.a2a_server:app", reload=True, port=7003)
