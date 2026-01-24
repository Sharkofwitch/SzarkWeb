"""
Data models for SzarkWeb.

Defines data structures for requests, responses, history, and tabs.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Optional, List


@dataclass
class SzpRequest:
    """Represents a SZP request."""

    method: str
    path: str
    headers: Dict[str, str] = field(default_factory=dict)
    body: str = ""

    def __repr__(self) -> str:
        return f"<SzpRequest {self.method} {self.path}>"


@dataclass
class SzpResponse:
    """Represents a SZP response."""

    status_code: int
    status_text: str
    headers: Dict[str, str] = field(default_factory=dict)
    body: str = ""
    error: Optional[str] = None

    def __repr__(self) -> str:
        return f"<SzpResponse {self.status_code} {self.status_text}>"


@dataclass
class HistoryEntry:
    """Represents an entry in the navigation history."""

    url: str
    timestamp: datetime = field(default_factory=datetime.now)
    title: Optional[str] = None  # Can be set to response status
    status_code: Optional[int] = None

    def __repr__(self) -> str:
        return f"<HistoryEntry {self.url} at {self.timestamp}>"


@dataclass
class Tab:
    """
    Represents a browser tab.
    
    TODO: Implement full tab support in UI once basic client is working.
    """

    id: str
    title: str
    current_url: Optional[str] = None
    history: List[HistoryEntry] = field(default_factory=list)
    is_active: bool = True

    def __repr__(self) -> str:
        return f"<Tab {self.title}>"


@dataclass
class AppState:
    """Global application state."""

    active_tab: Optional[Tab] = None
    all_tabs: List[Tab] = field(default_factory=list)
    history: List[HistoryEntry] = field(default_factory=list)
    last_response: Optional[SzpResponse] = None
    is_loading: bool = False
    error_message: Optional[str] = None
    
    # Navigation state
    navigation_history: List[str] = field(default_factory=list)
    navigation_index: int = -1

    def add_to_history(self, entry: HistoryEntry):
        """Add an entry to the global history (max 50 entries)."""
        self.history.insert(0, entry)
        if len(self.history) > 50:
            self.history = self.history[:50]

    def clear_error(self):
        """Clear the current error message."""
        self.error_message = None
    
    def can_navigate_back(self) -> bool:
        """Check if back navigation is possible."""
        return self.navigation_index > 0
    
    def can_navigate_forward(self) -> bool:
        """Check if forward navigation is possible."""
        return self.navigation_index < len(self.navigation_history) - 1
    
    def add_navigation_entry(self, url: str):
        """Add URL to navigation history."""
        # Remove any forward history if we're navigating from middle of stack
        if self.navigation_index < len(self.navigation_history) - 1:
            self.navigation_history = self.navigation_history[:self.navigation_index + 1]
        
        # Add new URL
        self.navigation_history.append(url)
        self.navigation_index = len(self.navigation_history) - 1
