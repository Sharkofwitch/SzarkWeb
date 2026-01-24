"""
SzarkWeb - A minimalist native browser for the SZP (Szark Protocol).

This is the main package for the SzarkWeb desktop application.
"""

__version__ = "0.2.0"
__author__ = "Szark"

# Public API
from szarkweb.core.models import SzpRequest, SzpResponse, HistoryEntry
from szarkweb.protocol.szp_client import SzpClient
from szarkweb.protocol.szp_parser import SzpRequestParser, SzpResponseParser

__all__ = [
    "SzpRequest",
    "SzpResponse",
    "HistoryEntry",
    "SzpClient",
    "SzpRequestParser",
    "SzpResponseParser",
]
