"""
SZP Server Stub - A simple demo server for testing the SzarkWeb client.

Listens on localhost:9042 and responds to simple requests with predefined content.
"""

import socket
import threading
import time
from socketserver import ThreadingTCPServer, BaseRequestHandler
from typing import Optional

from szarkweb.protocol.szp_parser import SzpRequest, SzpResponse, SzpRequestParser
from szarkweb.utils.logger import log


class SzpServerHandler(BaseRequestHandler):
    """Handler for individual client connections to the SZP server."""

    def handle(self):
        """Handle a client connection."""
        try:
            # Receive request
            data = self.request.recv(4096)
            if not data:
                return

            log.debug(f"Received {len(data)} bytes from {self.client_address[0]}", "SzpServer")

            # Parse request
            request = SzpRequestParser.parse(data)
            if not request:
                log.warning("Failed to parse request", "SzpServer")
                response = SzpResponse(400, "Bad Request", {}, "Invalid SZP request")
                self.request.sendall(response.to_bytes())
                return

            log.info(f"Request: {request.method} {request.path}", "SzpServer")

            # Route to appropriate handler
            response = self._route_request(request)

            # Send response
            self.request.sendall(response.to_bytes())
            log.debug("Response sent", "SzpServer")

        except Exception as e:
            log.error(f"Error handling request: {e}", "SzpServer")
            try:
                response = SzpResponse(500, "Internal Server Error", {}, "Server error")
                self.request.sendall(response.to_bytes())
            except:
                pass

    def _route_request(self, request: SzpRequest) -> SzpResponse:
        """
        Route a request to the appropriate handler based on path.

        Args:
            request: The parsed SZP request

        Returns:
            SzpResponse to send back to client
        """
        path = request.path.rstrip("/")

        # Route based on path
        if path == "" or path == "/":
            return self._handle_root(request)
        elif path == "/welcome":
            return self._handle_welcome(request)
        elif path == "/time":
            return self._handle_time(request)
        elif path == "/echo":
            return self._handle_echo(request)
        else:
            return SzpResponse(404, "Not Found", {}, f"Path '{request.path}' not found")

    @staticmethod
    def _handle_root(request: SzpRequest) -> SzpResponse:
        """Handle requests to the root path."""
        body = """Welcome to SzarkWeb Demo Server!

This is the root path (/).

Try these paths:
- /welcome  : Introduction to SzarkWeb
- /time     : Current server time
- /echo     : Echo your request (POST)

Protocol: SZP/1.0
Server: SzarkWeb Demo Server/0.1
"""
        return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, body)

    @staticmethod
    def _handle_welcome(request: SzpRequest) -> SzpResponse:
        """Handle requests to /welcome."""
        body = """╔════════════════════════════════════════════════════════════╗
║                   Welcome to SzarkWeb!                      ║
╚════════════════════════════════════════════════════════════╝

SzarkWeb is a minimalist, modern browser for the SZP (Szark Protocol).

Key Features:
• Custom protocol (SZP) instead of HTTP
• Native desktop application
• Modular, extensible architecture
• Modern dark theme

Getting Started:
1. The server is running at localhost:9042
2. Visit szp://localhost:9042/time to see the current time
3. Try other paths like / or /echo

SZP Protocol:
The Szark Protocol is a text-based protocol similar to HTTP but
tailored for the SzarkWeb ecosystem. It uses:
- REQUEST/RESPONSE format
- Header fields for metadata
- Plain text or structured content

Enjoy exploring! 🚀
"""
        return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, body)

    @staticmethod
    def _handle_time(request: SzpRequest) -> SzpResponse:
        """Handle requests to /time."""
        current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        body = f"""Current Server Time
════════════════════

{current_time}

Timezone: Local

Next update: Refresh the page to get the latest time
"""
        return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, body)

    @staticmethod
    def _handle_echo(request: SzpRequest) -> SzpResponse:
        """Handle requests to /echo (echo back the request)."""
        body = f"""Echo Response
═════════════

Your request:
Method: {request.method}
Path: {request.path}
Headers:
"""
        for key, value in request.headers.items():
            body += f"  {key}: {value}\n"

        if request.body:
            body += f"\nBody:\n{request.body}"

        return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, body)


class SzpServer:
    """
    A simple SZP server for testing.

    Listens on localhost:9042 by default.
    """

    def __init__(self, host: str = "localhost", port: int = 9042):
        """
        Initialize the SZP server.

        Args:
            host: Host to bind to
            port: Port to listen on
        """
        self.host = host
        self.port = port
        self.server: Optional[ThreadingTCPServer] = None
        self.thread: Optional[threading.Thread] = None
        self.running = False

    def start(self) -> bool:
        """
        Start the server in a background thread.

        Returns:
            True if server started successfully, False otherwise
        """
        try:
            log.info(f"Starting SZP server on {self.host}:{self.port}...", "SzpServer")

            # Create server
            self.server = ThreadingTCPServer(
                (self.host, self.port), SzpServerHandler
            )
            self.running = True

            # Start server in background thread
            self.thread = threading.Thread(target=self._run_server, daemon=True)
            self.thread.start()

            log.info("SZP server started successfully", "SzpServer")
            return True

        except Exception as e:
            log.error(f"Failed to start server: {e}", "SzpServer")
            self.running = False
            return False

    def _run_server(self):
        """Run the server's main loop."""
        try:
            if self.server:
                self.server.serve_forever()
        except Exception as e:
            log.error(f"Server error: {e}", "SzpServer")
        finally:
            self.running = False

    def stop(self):
        """Stop the server."""
        if self.server:
            log.info("Stopping SZP server...", "SzpServer")
            self.server.shutdown()
            self.server.server_close()
            self.running = False
            log.info("SZP server stopped", "SzpServer")

    def is_running(self) -> bool:
        """Check if the server is running."""
        return self.running


# Convenience function for starting a demo server
def start_demo_server(host: str = "localhost", port: int = 9042) -> SzpServer:
    """
    Start a demo SZP server.

    Args:
        host: Host to bind to
        port: Port to listen on

    Returns:
        SzpServer instance
    """
    server = SzpServer(host, port)
    server.start()
    return server
