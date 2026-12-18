#!/usr/bin/env python3
"""Minimal MCP Server with FastMCP - SSE-enabled Solution"""

import os
import uvicorn
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

mcp = FastMCP(
    "Simple Server",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False,
    ),
)


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers"""
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    return a * b


def main():
    """Run the server"""
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))

    print("Starting MCP server in SSE mode...")
    print(f"HOST: {host}")
    print(f"PORT: {port}")
    print("MCP SSE endpoint will be available at the server URL + /sse")

    if host == "0.0.0.0" or os.getenv("RAILWAY_ENVIRONMENT"):
        print("🚀 PRODUCTION MODE: Using FastMCP's SSE app directly")

        try:
            app = mcp.sse_app()

            if app is None:
                raise AttributeError("sse_app() returned None")

            print("✅ SUCCESS: Got SSE app from FastMCP!")
            print(f"App type: {type(app)}")
            print(f"Running uvicorn on {host}:{port}")

            uvicorn.run(app, host=host, port=port, log_level="info", access_log=True)

        except Exception as e:
            print(f"❌ Could not get SSE app: {e}")
            print("🔄 Falling back to FastMCP default...")

            mcp.run(transport="sse")
    else:
        print("🏠 LOCAL DEVELOPMENT: Using FastMCP default")
        mcp.run(transport="sse")


if __name__ == "__main__":
    main()
