"""
SZP Server Stub - A simple demo server for testing the SzarkWeb client.

Listens on localhost:9042 and responds to simple requests with predefined content.
"""

import socket
import threading
import time
from socketserver import ThreadingTCPServer, BaseRequestHandler
from typing import Optional, Dict

from szarkweb.protocol.szp_parser import SzpRequest, SzpResponse, SzpRequestParser
from szarkweb.protocol.domain_content import DomainContentProvider
from szarkweb.utils.logger import log


class SzpServerHandler(BaseRequestHandler):
    """Handler for individual client connections to the SZP server."""

    # Class-level content provider (shared across all requests)
    _content_provider = DomainContentProvider()
    
    # In-memory data storage for POST/PUT/DELETE demonstrations
    _data_store: Dict[str, str] = {}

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
        
        # Check if this is a domain-based request
        # Extract host from headers if present
        host = request.headers.get("Host", "")
        
        # Handle domain content
        if host in ["szp.news", "szp.dev", "szp.art", "szp.data", "szp.social"]:
            return self._handle_domain_request(host, path, request)

        # Standard routes
        if path == "" or path == "/":
            return self._handle_root(request)
        elif path == "/welcome":
            return self._handle_welcome(request)
        elif path == "/time":
            return self._handle_time(request)
        elif path == "/echo":
            return self._handle_echo(request)
        elif path == "/domains":
            return self._handle_domains(request)
        elif path.startswith("/api/data"):
            return self._handle_api_data(request, path)
        else:
            return SzpResponse(404, "Not Found", {}, f"Path '{request.path}' not found")

    @staticmethod
    def _handle_root(request: SzpRequest) -> SzpResponse:
        """Handle requests to the root path."""
        body = """╔════════════════════════════════════════════════════════════╗
║          Welcome to SzarkWeb Demo Server!                  ║
╚════════════════════════════════════════════════════════════╝

This is the root path (/).

📍 STANDARD PATHS:
──────────────────
• /welcome  : Introduction to SzarkWeb
• /time     : Current server time
• /echo     : Echo your request
• /domains  : List all available domains

🌐 INNOVATIVE DOMAINS:
──────────────────────
• szp://szp.news/    : Tech news & updates
• szp://szp.dev/     : Developer resources
• szp://szp.art/     : Creative ASCII art
• szp://szp.data/    : Statistics & analytics
• szp://szp.social/  : Community feed

🔧 REST API DEMO:
─────────────────
• GET    /api/data         : List all stored data
• GET    /api/data/[id]    : Get specific item
• POST   /api/data         : Create new item (requires body)
• PUT    /api/data/[id]    : Update item (requires body)
• DELETE /api/data/[id]    : Delete item

Protocol: SZP/1.0
Server: SzarkWeb Demo Server/0.2
Methods: GET, POST, PUT, DELETE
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
    
    @staticmethod
    def _handle_domains(request: SzpRequest) -> SzpResponse:
        """Handle requests to /domains - list available domains with easy-access URLs."""
        body = """╔══════════════════════════════════════════════════════════════╗
║                  AVAILABLE SZP DOMAINS                      ║
║           All domains are clickable - copy to address bar  ║
╚══════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📰 TECH NEWS & UPDATES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URL:  szp://szp.news/
Type: Tech News & Community Updates
Feed: Browse all news articles
Item: szp://szp.news/item/news-001
      → "SZP Protocol Reaches v1.0"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💻 DEVELOPER RESOURCES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URL:  szp://szp.dev/
Type: Documentation & Tutorials
Feed: Browse all developer content
Item: szp://szp.dev/item/dev-001
      → "SZP Protocol Specification"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎨 CREATIVE CONTENT & ASCII ART
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URL:  szp://szp.art/
Type: ASCII Art Galleries & Code Poetry
Feed: Browse all creative works
Item: szp://szp.art/item/art-001
      → "ASCII Gallery: Digital Dreams"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 STATISTICS & ANALYTICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URL:  szp://szp.data/
Type: Protocol Statistics & Adoption Data
Feed: Browse all analytics data
Item: szp://szp.data/item/data-001
      → "Protocol Adoption Statistics Q1 2026"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💬 COMMUNITY FEED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URL:  szp://szp.social/
Type: Community Updates & Social Content
Feed: Browse all community posts
Item: szp://szp.social/item/social-001
      → "Community Updates Feed"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

HOW TO VISIT A DOMAIN:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Copy the URL from above (e.g., szp://szp.news/)
2. Click on the address bar
3. Paste the URL
4. Press Enter

Each domain contains multiple items accessible via:
  szp://<domain>/item/<item-id>

For example:
  - szp://szp.news/item/news-001
  - szp://szp.dev/item/dev-001
  - szp://szp.art/item/art-001
  - etc.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

OTHER FEATURES:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
- szp://localhost:9042/api/data      REST API Demo (GET/POST/PUT/DELETE)
- szp://localhost:9042/welcome       Welcome page with getting started
- szp://localhost:9042/time          Current server time
- szp://localhost:9042/echo          Echo your requests
- szp://localhost:9042/               Root directory with help

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, body)

    def _handle_domain_request(self, domain: str, path: str, request: SzpRequest) -> SzpResponse:
        """Handle requests to special domains."""
        # Root path - show domain feed
        if path == "" or path == "/":
            content = self._content_provider.get_domain_content(domain)
            if content:
                return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, content)
        
        # Item path - show specific item
        elif path.startswith("/item/"):
            item_id = path.split("/item/")[1]
            content = self._content_provider.get_item(domain, item_id)
            if content:
                return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, content)
            else:
                return SzpResponse(404, "Not Found", {}, f"Item {item_id} not found")
        
        return SzpResponse(404, "Not Found", {}, f"Path '{path}' not found on {domain}")

    def _handle_api_data(self, request: SzpRequest, path: str) -> SzpResponse:
        """Handle RESTful API requests demonstrating POST/PUT/DELETE."""
        # Extract ID if present
        parts = path.split("/")
        resource_id = parts[3] if len(parts) > 3 else None
        
        if request.method == "GET":
            if resource_id:
                # Get specific item
                data = self._data_store.get(resource_id)
                if data:
                    return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, 
                                     f"Data for ID {resource_id}:\n{data}")
                else:
                    return SzpResponse(404, "Not Found", {}, f"Resource {resource_id} not found")
            else:
                # List all items
                if self._data_store:
                    body = "Stored Data:\n" + "\n".join(
                        f"  {k}: {v[:50]}..." if len(v) > 50 else f"  {k}: {v}"
                        for k, v in self._data_store.items()
                    )
                else:
                    body = "No data stored yet. Try POST to /api/data"
                return SzpResponse(200, "OK", {"Content-Type": "text/plain"}, body)
        
        elif request.method == "POST":
            # Create new resource
            if not request.body:
                return SzpResponse(400, "Bad Request", {}, "Body required for POST")
            
            # Generate ID
            new_id = f"item-{len(self._data_store) + 1}"
            self._data_store[new_id] = request.body
            
            return SzpResponse(201, "Created", {"Content-Type": "text/plain"},
                             f"Resource created with ID: {new_id}\n\nAccess at: /api/data/{new_id}")
        
        elif request.method == "PUT":
            if not resource_id:
                return SzpResponse(400, "Bad Request", {}, "Resource ID required for PUT")
            if not request.body:
                return SzpResponse(400, "Bad Request", {}, "Body required for PUT")
            
            # Update resource
            self._data_store[resource_id] = request.body
            return SzpResponse(200, "OK", {"Content-Type": "text/plain"},
                             f"Resource {resource_id} updated successfully")
        
        elif request.method == "DELETE":
            if not resource_id:
                return SzpResponse(400, "Bad Request", {}, "Resource ID required for DELETE")
            
            # Delete resource
            if resource_id in self._data_store:
                del self._data_store[resource_id]
                return SzpResponse(200, "OK", {"Content-Type": "text/plain"},
                                 f"Resource {resource_id} deleted successfully")
            else:
                return SzpResponse(404, "Not Found", {}, f"Resource {resource_id} not found")
        
        return SzpResponse(405, "Method Not Allowed", {}, 
                         f"Method {request.method} not supported for this endpoint")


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
