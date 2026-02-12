# A2A Agno Demo

A Python project demonstrating Agno integration with A2A (Agent-to-Agent) protocol, managed with `uv`.

This project includes two specialized agents:
- **Hotel Booking Agent**: Searches and books hotels using web search and demo tools
- **Flight Search Agent**: Searches and books flights using web search and demo tools

## Setup

Install dependencies:
```bash
uv sync
```

If you encounter cache permission issues, you can try:
```bash
# Use a temporary cache directory
UV_CACHE_DIR=/tmp/uv-cache uv sync

# Or install agno directly
uv add agno
```

## Running the A2A Server

Start the A2A server to expose both agents via the A2A protocol:

```bash
uv run python -m a2a_agno_demo.a2a_server
```

The server will start on `http://localhost:7003` by default.

### Model Configuration

Agents use `qwen3-coder:30b` by default (better tool-calling than gpt-oss:20b). Override via env vars:

```bash
AGENT_MODEL_ID=qwen3-coder:30b  # or qwen3-coder:480b-cloud, Nemotron-3-Nano-30B, etc.
AGENT_MODEL_HOST=http://devserver.zosma.ai:11434
uv run python -m a2a_agno_demo.a2a_server
```

### Available Agents

- **Hotel Booking Agent**: `/a2a/agents/hotel-booking-agent/`
- **Flight Search Agent**: `/a2a/agents/flight-search-agent/`

### A2A Endpoints

For each agent, the following endpoints are available:

#### Agent Discovery
- **Agent Card**: `GET /a2a/agents/{id}/.well-known/agent-card.json`
  - Returns the agent card describing the agent in A2A format

#### Message Endpoints
- **Send Message** (non-streaming): `POST /a2a/agents/{id}/v1/message:send`
  - Sends a message to the agent and returns the complete response
  
- **Stream Message**: `POST /a2a/agents/{id}/v1/message:stream`
  - Sends a message to the agent and streams responses as events

### Example Usage

#### Using curl to send a message:

```bash
# Hotel booking agent
curl -X POST http://localhost:7003/a2a/agents/hotel-booking-agent/v1/message:send \
  -H "Content-Type: application/json" \
  -d '{"message": "Search for hotels in Paris from 2026-03-01 to 2026-03-05 for 2 guests"}'

# Flight search agent
curl -X POST http://localhost:7003/a2a/agents/flight-search-agent/v1/message:send \
  -H "Content-Type: application/json" \
  -d '{"message": "Search for flights from NYC to LAX on 2026-03-01"}'
```

#### Using Python A2AClient:

```python
from agno.client.a2a import A2AClient

# Connect to hotel booking agent
hotel_client = A2AClient("http://localhost:7003/a2a/agents/hotel-booking-agent")
result = await hotel_client.send_message(message="Search for hotels in Paris")

# Connect to flight search agent
flight_client = A2AClient("http://localhost:7003/a2a/agents/flight-search-agent")
result = await flight_client.send_message(message="Search for flights from NYC to LAX")
```

#### Using RemoteAgent:

```python
from agno.agent import RemoteAgent

# Hotel booking agent
hotel_agent = RemoteAgent(
    base_url="http://localhost:7003",
    agent_id="hotel-booking-agent",
    protocol="a2a",
)
response = await hotel_agent.arun("Search for hotels in Paris")

# Flight search agent
flight_agent = RemoteAgent(
    base_url="http://localhost:7003",
    agent_id="flight-search-agent",
    protocol="a2a",
)
response = await flight_agent.arun("Search for flights from NYC to LAX")
```

## Development

This project uses `uv` as the package manager. To add new dependencies:

```bash
uv add <package-name>
```

## Project Structure

```
a2a-agno-demo/
├── src/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── hotel_booking_agent.py    # Hotel booking agent
│   │   ├── flight_search_agent.py    # Flight search agent
│   │   └── tools.py                   # Custom demo tools
│   └── a2a_agno_demo/
│       ├── __init__.py
│       ├── main.py                    # Main entry point
│       └── a2a_server.py             # A2A server setup
├── pyproject.toml
├── README.md
└── .gitignore
```

## Features

### Agents

Both agents include:
- **Web Search Tools**: DuckDuckGo and WebSearch for real-time information
- **Demo Tools**: Custom tools that generate realistic mock data for testing
- **Structured I/O**: Pydantic models for input validation and output formatting

### Hotel Booking Agent

- Search hotels by location, dates, guests, and rooms
- Book hotels and receive confirmation details
- Uses web search for real hotel data or demo tools for mock data

### Flight Search Agent

- Search flights by origin, destination, dates, passengers, and class
- Book flights and receive confirmation details
- Supports one-way and round-trip searches
- Uses web search for real flight data or demo tools for mock data

## References

- [Agno A2A Documentation](https://docs.agno.com/agent-os/interfaces/a2a/introduction)
- [A2A Protocol Specification](https://a2a-protocol.org/latest/)
- [Mastra Travel Agent Receptionist Demo](https://github.com/Shanvit7/a2a-mastra-demo) – Mastra-based receptionist that calls these agents via A2A
