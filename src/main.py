"""
Sehr Ka Sindh Board 9th-10th Maths Helper
Karachi BSEK Reduced Syllabus 2025 - Modular Edition 📚

Main entry point that imports and registers all tool modules.
"""

import sys
from fastmcp import FastMCP

# Create the MCP server instance
mcp = FastMCP("Sehr Ka Sindh Board 9th-10th Maths Helper (Karachi BSEK Reduced 2025) 📚")


def run() -> None:
    """Run the MCP server."""
    try:
        # ===========================================
        # Core Math Tools
        # ===========================================
        from . import definitions
        from . import arithmetic
        from . import algebra
        from . import trigonometry
        from . import geometry
        from . import matrices
        from . import proportion
        from . import sequences
        
        # ===========================================
        # BSEK Syllabus Tools (Class 9 & 10)
        # ===========================================
        from .tools import theorems
        from .tools import exercises
        from .tools import constructions
        from .tools import mcqs
        
        # Start the server
        mcp.run()
    except ImportError as e:
        print(f"Error: Module import failed - {e}", file=sys.stderr)
        print("Make sure all dependencies are installed: pip install fastmcp sympy", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: Server start failed - {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    run()
