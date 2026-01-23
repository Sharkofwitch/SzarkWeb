#!/usr/bin/env python3
"""
Run SzarkWeb Demo Server Only

This script starts only the demo SZP server without the GUI.

Usage:
    python run_server.py              # Start on default port 9042
    python run_server.py --port 8000  # Start on custom port
"""

import sys
import argparse
import time

from szarkweb.protocol.szp_server_stub import start_demo_server
from szarkweb.utils.logger import log


def main():
    """Main entry point for server-only mode."""
    parser = argparse.ArgumentParser(
        description="Run SzarkWeb demo server"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=9042,
        help="Port to listen on (default: 9042)",
    )
    parser.add_argument(
        "--host",
        type=str,
        default="localhost",
        help="Host to bind to (default: localhost)",
    )

    args = parser.parse_args()

    log.info("=" * 60, "server")
    log.info("SzarkWeb Demo Server v0.1.0", "server")
    log.info("=" * 60, "server")

    # Start server
    log.info(f"Starting server on {args.host}:{args.port}...", "server")
    server = start_demo_server(args.host, args.port)

    if not server.is_running():
        log.error("Failed to start server", "server")
        sys.exit(1)

    log.info("Server is running. Press Ctrl+C to stop.", "server")
    log.info(f"Try connecting to: szp://localhost:{args.port}/welcome", "server")

    # Keep running until interrupted
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        log.info("Shutting down server...", "server")
        server.stop()
        log.info("Server stopped", "server")


if __name__ == "__main__":
    main()
