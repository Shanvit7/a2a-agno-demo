"""Main entry point for the A2A Agno Demo application."""

import agno


def main():
    """Main function to run the demo."""
    print("A2A Agno Demo initialized!")
    print(f"Agno version: {agno.__version__ if hasattr(agno, '__version__') else 'unknown'}")


if __name__ == "__main__":
    main()
