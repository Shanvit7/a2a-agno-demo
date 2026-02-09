"""Main entry point for the A2A Agno Demo application."""

import agno


def main():
    """Main function to run the demo."""
    print("A2A Agno Demo initialized!")
    print(f"Agno version: {agno.__version__ if hasattr(agno, '__version__') else 'unknown'}")
    print("\nTo start the A2A server, run:")
    print("  uv run python -m a2a_agno_demo.a2a_server")


if __name__ == "__main__":
    main()
