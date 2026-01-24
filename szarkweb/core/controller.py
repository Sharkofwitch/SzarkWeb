"""
Application Controller - Mediates between UI and Protocol layers.

Handles navigation, history, and coordinates requests/responses.
"""

from typing import Optional, Callable
from datetime import datetime

from szarkweb.protocol.szp_client import SzpClient
from szarkweb.core.models import (
    AppState,
    SzpResponse,
    HistoryEntry,
    Tab,
)
from szarkweb.utils.logger import log


class AppController:
    """
    Application controller that coordinates UI and network operations.

    This is the central hub for the application logic.
    """

    def __init__(self):
        """Initialize the application controller."""
        self.state = AppState()
        self.client = SzpClient(timeout=5)

        # Callback functions for UI updates
        self._on_response_callback: Optional[Callable] = None
        self._on_loading_callback: Optional[Callable] = None
        self._on_error_callback: Optional[Callable] = None

        # Initialize with a default tab
        self._init_default_tab()

        log.info("AppController initialized", "AppController")

    def _init_default_tab(self):
        """Initialize the default tab."""
        tab = Tab(id="tab-0", title="Welcome")
        self.state.all_tabs.append(tab)
        self.state.active_tab = tab

    def set_on_response_callback(self, callback: Callable):
        """
        Register a callback to be called when a response is received.

        Args:
            callback: Function that takes (response: SzpResponse) as parameter
        """
        self._on_response_callback = callback

    def set_on_loading_callback(self, callback: Callable):
        """
        Register a callback to be called when loading state changes.

        Args:
            callback: Function that takes (is_loading: bool) as parameter
        """
        self._on_loading_callback = callback

    def set_on_error_callback(self, callback: Callable):
        """
        Register a callback to be called when an error occurs.

        Args:
            callback: Function that takes (error: str) as parameter
        """
        self._on_error_callback = callback

    def navigate_to(self, url: str):
        """
        Navigate to a given SZP URL.

        This is the main entry point for navigation from the UI.

        Args:
            url: The SZP URL to navigate to
        """
        # Notify UI that loading has started
        self._set_loading(True)
        self.state.clear_error()

        log.info(f"Navigating to: {url}", "AppController")

        # Fetch the resource
        response = self.client.fetch(url)

        if response is None:
            # Error occurred
            error_msg = "Failed to fetch resource"
            self._set_error(error_msg)
            self._set_loading(False)
            return

        # Store response
        self.state.last_response = response

        # Add to history
        status = f"{response.status_code} {response.status_text}"
        history_entry = HistoryEntry(
            url=url,
            title=status,
            status_code=response.status_code,
        )
        self.state.add_to_history(history_entry)

        # Update active tab
        if self.state.active_tab:
            self.state.active_tab.current_url = url
            self.state.active_tab.history.append(history_entry)

        # Notify UI
        if self._on_response_callback:
            self._on_response_callback(response)

        self._set_loading(False)

    def _set_loading(self, is_loading: bool):
        """
        Set the loading state and notify UI.

        Args:
            is_loading: Whether the app is loading
        """
        self.state.is_loading = is_loading
        if self._on_loading_callback:
            self._on_loading_callback(is_loading)

    def _set_error(self, error_msg: str):
        """
        Set an error message and notify UI.

        Args:
            error_msg: The error message
        """
        self.state.error_message = error_msg
        if self._on_error_callback:
            self._on_error_callback(error_msg)

    def get_history(self) -> list:
        """
        Get the navigation history.

        Returns:
            List of HistoryEntry objects
        """
        return self.state.history

    def get_last_response(self) -> Optional[SzpResponse]:
        """
        Get the last response received.

        Returns:
            The last SzpResponse, or None if none has been received
        """
        return self.state.last_response

    def can_navigate_back(self) -> bool:
        """Check if back navigation is available."""
        return self.state.can_navigate_back()
    
    def can_navigate_forward(self) -> bool:
        """Check if forward navigation is available."""
        return self.state.can_navigate_forward()
    
    def navigate_back(self) -> Optional[str]:
        """
        Navigate back in history.
        
        Returns:
            The URL to navigate to, or None if back navigation not possible
        """
        if not self.state.can_navigate_back():
            return None
        
        self.state.navigation_index -= 1
        url = self.state.navigation_history[self.state.navigation_index]
        log.info(f"Navigating back to: {url}", "AppController")
        return url
    
    def navigate_forward(self) -> Optional[str]:
        """
        Navigate forward in history.
        
        Returns:
            The URL to navigate to, or None if forward navigation not possible
        """
        if not self.state.can_navigate_forward():
            return None
        
        self.state.navigation_index += 1
        url = self.state.navigation_history[self.state.navigation_index]
        log.info(f"Navigating forward to: {url}", "AppController")
        return url
    #
    # def add_bookmark(self, url: str, title: str):
    #     """Add a bookmark."""
    #     pass
    #
    # def get_bookmarks(self) -> List[HistoryEntry]:
    #     """Get all bookmarks."""
    #     pass
    #
    # def create_new_tab(self) -> Tab:
    #     """Create a new tab."""
    #     pass
    #
    # def close_tab(self, tab_id: str):
    #     """Close a tab."""
    #     pass
    #
    # def set_active_tab(self, tab_id: str):
    #     """Switch to a different tab."""
    #     pass
