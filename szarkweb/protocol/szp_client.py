"""
SZP Client - TCP client for communicating with SZP servers.

Handles connection, request sending, and response receiving.
"""

import socket
from typing import Optional, Tuple
from urllib.parse import urlparse

from szarkweb.protocol.szp_parser import SzpRequest, SzpResponse, SzpResponseParser
from szarkweb.utils.logger import log


# Protocol constants
DEFAULT_PORT = 9042
ENCODING = "utf-8"
DEFAULT_TIMEOUT = 5  # seconds


class SzpClient:
    """
    A client for communicating with SZP servers.

    Handles URL parsing, TCP connection, request/response handling.
    """

    def __init__(self, timeout: int = DEFAULT_TIMEOUT):
        """
        Initialize the SZP client.

        Args:
            timeout: Socket timeout in seconds
        """
        self.timeout = timeout

    def parse_szp_url(self, url: str) -> Optional[Tuple[str, int, str]]:
        """
        Parse an SZP URL into (host, port, path) components.

        Supported formats:
        - szp://localhost:9042/welcome
        - szp://localhost/time
        - szp://192.168.1.1:8080/

        Args:
            url: The SZP URL to parse

        Returns:
            Tuple of (host, port, path) or None if parsing failed
        """
        try:
            parsed = urlparse(url)

            # Check protocol
            if parsed.scheme != "szp":
                log.error(f"Invalid protocol: {parsed.scheme}, expected 'szp'", "SzpClient")
                return None

            # Extract host
            host = parsed.hostname
            if not host:
                log.error("No host in URL", "SzpClient")
                return None

            # Extract port (default to 9042)
            port = parsed.port if parsed.port else DEFAULT_PORT

            # Extract path (default to /)
            path = parsed.path if parsed.path else "/"

            log.debug(f"Parsed URL: host={host}, port={port}, path={path}", "SzpClient")
            return (host, port, path)

        except Exception as e:
            log.error(f"Error parsing URL: {e}", "SzpClient")
            return None

    def fetch(self, url: str) -> Optional[SzpResponse]:
        """
        Fetch a resource from an SZP server.

        Args:
            url: The SZP URL to fetch

        Returns:
            SzpResponse object, or None if request failed
        """
        # Parse URL
        parsed = self.parse_szp_url(url)
        if not parsed:
            return None

        host, port, path = parsed

        # Create request
        request = SzpRequest("GET", path)
        
        # Add Host header for domain-based routing
        request.headers["Host"] = host
        
        # Route virtual domains to localhost while preserving Host header
        VIRTUAL_DOMAINS = ["szp.news", "szp.dev", "szp.art", "szp.data", "szp.social"]
        server_host = "localhost" if host in VIRTUAL_DOMAINS else host
        
        return self._send_request(server_host, port, request)

    def _send_request(
        self, host: str, port: int, request: SzpRequest
    ) -> Optional[SzpResponse]:
        """
        Send an SZP request to a server and receive the response.

        Args:
            host: Server hostname or IP
            port: Server port
            request: SzpRequest object to send

        Returns:
            SzpResponse object, or None if request failed
        """
        try:
            log.info(f"Connecting to {host}:{port}", "SzpClient")

            # Create socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)

            try:
                # Connect to server
                sock.connect((host, port))
                log.debug(f"Connected to {host}:{port}", "SzpClient")

                # Send request
                request_bytes = request.to_bytes()
                log.debug(f"Sending request: {request.method} {request.path}", "SzpClient")
                sock.sendall(request_bytes)

                # Receive response
                response_data = b""
                while True:
                    try:
                        chunk = sock.recv(4096)
                        if not chunk:
                            break
                        response_data += chunk
                    except socket.timeout:
                        # Timeout is okay, we just stop receiving
                        break

                if not response_data:
                    log.error("No response received from server", "SzpClient")
                    return None

                log.debug(f"Received {len(response_data)} bytes", "SzpClient")

                # Parse response
                response = SzpResponseParser.parse(response_data)
                if response:
                    log.info(
                        f"Response: {response.status_code} {response.status_text}",
                        "SzpClient",
                    )
                    return response
                else:
                    log.error("Failed to parse response", "SzpClient")
                    return None

            finally:
                sock.close()
                log.debug("Connection closed", "SzpClient")

        except socket.timeout:
            log.error(f"Timeout connecting to {host}:{port}", "SzpClient")
            return None
        except socket.gaierror as e:
            log.error(f"DNS error for {host}: {e}", "SzpClient")
            return None
        except ConnectionRefusedError:
            log.error(f"Connection refused by {host}:{port}", "SzpClient")
            return None
        except Exception as e:
            log.error(f"Error: {type(e).__name__}: {e}", "SzpClient")
            return None
