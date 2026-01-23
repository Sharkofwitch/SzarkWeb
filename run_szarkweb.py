#!/usr/bin/env python3
"""
SzarkWeb Main Entry Point

Starts the SzarkWeb browser application.

Usage:
    python run_szarkweb.py              # Start with demo server
    python run_szarkweb.py --no-server  # Start without demo server
    python run_szarkweb.py --server-only # Run only the demo server
"""

import sys
import argparse
import time
from typing import Optional

from PySide6.QtWidgets import QApplication

from szarkweb.ui.main_window import MainWindow
from szarkweb.protocol.szp_server_stub import start_demo_server, SzpServer
from szarkweb.utils.logger import log


def start_application(
    with_server: bool = True,
    server_only: bool = False,
    initial_url: str = "szp://localhost:9042/welcome",
) -> Optional[SzpServer]:
    """
    Start the SzarkWeb application.

    Args:
        with_server: Whether to start the demo server
        server_only: If True, only start the server (no GUI)
        initial_url: Initial URL to load in the browser

    Returns:
        The SzpServer instance if server was started, None otherwise
    """
    server = None

    # Start demo server if requested
    if with_server:
        log.info("Starting demo SZP server...", "main")
        server = start_demo_server("localhost", 9042)
        
        if not server.is_running():
            log.error("Failed to start demo server", "main")
            return None
        
        # Wait a moment for server to be ready
        time.sleep(0.5)

    # Exit if only server was requested
    if server_only:
        log.info("Server-only mode. Press Ctrl+C to stop.", "main")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            log.info("Shutting down server...", "main")
            if server:
                server.stop()
        return server

    # Start GUI application
    log.info("Starting SzarkWeb GUI application...", "main")
    app = QApplication(sys.argv)

    # Create and show main window
    main_window = MainWindow()
    main_window.show()

    # Load initial page
    main_window.load_initial_page(initial_url)

    log.info("Application started successfully", "main")

    # Run event loop
    exit_code = app.exec()

    # Clean up
    log.info("Application shutting down...", "main")
    if server:
        server.stop()

    return server


def parse_arguments():
    """
    Parse command-line arguments.

    Returns:
        Parsed arguments
    """
    parser = argparse.ArgumentParser(
        description="SzarkWeb - A minimalist browser for the SZP protocol"
    )
    
    parser.add_argument(
        "--no-server",
        action="store_true",
        help="Do not start the demo server",
    )
    
    parser.add_argument(
        "--server-only",
        action="store_true",
        help="Only run the demo server (no GUI)",
    )
    
    parser.add_argument(
        "--port",
        type=int,
        default=9042,
        help="Port for the demo server (default: 9042)",
    )
    
    parser.add_argument(
        "--url",
        type=str,
        default="szp://localhost:9042/welcome",
        help="Initial URL to load in the browser",
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    return parser.parse_args()


def main():
    """Main entry point."""
    args = parse_arguments()

    log.info("=" * 60, "main")
    log.info("SzarkWeb v0.1.0 - Minimalist SZP Browser", "main")
    log.info("=" * 60, "main")

    # Determine which mode to run in
    with_server = not args.no_server
    server_only = args.server_only

    # Adjust port if specified
    if args.port != 9042 and not server_only:
        # For GUI mode, we might want to use a different URL if port is different
        # For now, keep it simple - server always runs on specified port
        pass

    # Start application
    try:
        start_application(
            with_server=with_server,
            server_only=server_only,
            initial_url=args.url,
        )
        log.info("Application exited normally", "main")
    except KeyboardInterrupt:
        log.info("Application interrupted by user", "main")
        sys.exit(0)
    except Exception as e:
        log.error(f"Fatal error: {e}", "main")
        sys.exit(1)


if __name__ == "__main__":
    main()
