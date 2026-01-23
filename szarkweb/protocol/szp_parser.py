"""
SZP (Szark Protocol) Parser - Parsing and construction of SZP messages.

The SZP protocol is a text-based protocol with the following structure:

REQUEST format (client → server):
    REQUEST <method> <path> SZP/1.0
    Header-Name: Value
    Header-Name: Value
    
    [optional body]

RESPONSE format (server → client):
    RESPONSE <status_code> <status_text> SZP/1.0
    Header-Name: Value
    Content-Type: text/plain
    Content-Length: <n>
    
    [body bytes]
"""

from typing import Dict, Optional
import re


class SzpRequest:
    """Represents an SZP request (client → server)."""

    def __init__(
        self,
        method: str,
        path: str,
        headers: Optional[Dict[str, str]] = None,
        body: str = "",
    ):
        """
        Initialize an SZP request.

        Args:
            method: HTTP-like method (GET, POST, PUT, DELETE, etc.)
            path: Resource path (e.g., "/welcome")
            headers: Optional dictionary of headers
            body: Optional request body
        """
        self.method = method
        self.path = path
        self.headers = headers or {}
        self.body = body

        # Set standard headers
        if "User-Agent" not in self.headers:
            self.headers["User-Agent"] = "SzarkWeb/0.1"
        if self.body and "Content-Length" not in self.headers:
            self.headers["Content-Length"] = str(len(self.body.encode("utf-8")))

    def to_bytes(self) -> bytes:
        """
        Serialize the request to bytes.

        Returns:
            The request as bytes (ready to send via socket)
        """
        lines = []

        # Request line
        lines.append(f"REQUEST {self.method} {self.path} SZP/1.0")

        # Headers
        for key, value in self.headers.items():
            lines.append(f"{key}: {value}")

        # Empty line (end of headers)
        lines.append("")

        # Body
        if self.body:
            request_text = "\n".join(lines) + "\n" + self.body
        else:
            request_text = "\n".join(lines) + "\n"

        return request_text.encode("utf-8")

    def __repr__(self) -> str:
        return f"<SzpRequest {self.method} {self.path}>"


class SzpResponse:
    """Represents an SZP response (server → client)."""

    def __init__(
        self,
        status_code: int,
        status_text: str,
        headers: Optional[Dict[str, str]] = None,
        body: str = "",
    ):
        """
        Initialize an SZP response.

        Args:
            status_code: HTTP-like status code (200, 404, 500, etc.)
            status_text: Status text (e.g., "OK", "Not Found")
            headers: Optional dictionary of headers
            body: Response body
        """
        self.status_code = status_code
        self.status_text = status_text
        self.headers = headers or {}
        self.body = body

    def to_bytes(self) -> bytes:
        """
        Serialize the response to bytes.

        Returns:
            The response as bytes (ready to send via socket)
        """
        lines = []

        # Response line
        lines.append(f"RESPONSE {self.status_code} {self.status_text} SZP/1.0")

        # Headers
        for key, value in self.headers.items():
            lines.append(f"{key}: {value}")

        # Empty line (end of headers)
        lines.append("")

        # Body
        if self.body:
            response_text = "\n".join(lines) + "\n" + self.body
        else:
            response_text = "\n".join(lines) + "\n"

        return response_text.encode("utf-8")

    def __repr__(self) -> str:
        return f"<SzpResponse {self.status_code} {self.status_text}>"


class SzpRequestParser:
    """Parser for SZP requests."""

    @staticmethod
    def parse(data: bytes) -> Optional[SzpRequest]:
        """
        Parse an SZP request from bytes.

        Args:
            data: Request data as bytes

        Returns:
            Parsed SzpRequest or None if parsing failed
        """
        try:
            text = data.decode("utf-8")
            lines = text.split("\n")

            if len(lines) < 1:
                return None

            # Parse request line
            request_line = lines[0].strip()
            match = re.match(
                r"REQUEST\s+(\w+)\s+(.*?)\s+SZP/1\.0", request_line
            )
            if not match:
                return None

            method = match.group(1)
            path = match.group(2)

            # Parse headers
            headers = {}
            header_end_idx = 1
            for i in range(1, len(lines)):
                line = lines[i].strip()
                if not line:  # Empty line = end of headers
                    header_end_idx = i
                    break
                if ":" in line:
                    key, value = line.split(":", 1)
                    headers[key.strip()] = value.strip()

            # Parse body
            body = "\n".join(lines[header_end_idx + 1 :])

            return SzpRequest(method, path, headers, body)

        except Exception:
            return None


class SzpResponseParser:
    """Parser for SZP responses."""

    @staticmethod
    def parse(data: bytes) -> Optional[SzpResponse]:
        """
        Parse an SZP response from bytes.

        Args:
            data: Response data as bytes

        Returns:
            Parsed SzpResponse or None if parsing failed
        """
        try:
            text = data.decode("utf-8")
            lines = text.split("\n")

            if len(lines) < 1:
                return None

            # Parse response line
            response_line = lines[0].strip()
            match = re.match(
                r"RESPONSE\s+(\d+)\s+(.*?)\s+SZP/1\.0", response_line
            )
            if not match:
                return None

            status_code = int(match.group(1))
            status_text = match.group(2)

            # Parse headers
            headers = {}
            header_end_idx = 1
            for i in range(1, len(lines)):
                line = lines[i].strip()
                if not line:  # Empty line = end of headers
                    header_end_idx = i
                    break
                if ":" in line:
                    key, value = line.split(":", 1)
                    headers[key.strip()] = value.strip()

            # Parse body
            body = "\n".join(lines[header_end_idx + 1 :])

            return SzpResponse(status_code, status_text, headers, body)

        except Exception:
            return None
