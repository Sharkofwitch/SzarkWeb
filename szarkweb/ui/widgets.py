"""
Custom widgets for the SzarkWeb UI.

Includes AddressBar, ContentView, and other custom components.
"""

from typing import Callable, Optional
from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QPlainTextEdit,
    QLabel,
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

from szarkweb.ui.theme import Stylesheets, Sizes, Colors
from szarkweb.utils.logger import log


class AddressBar(QWidget):
    """
    Custom address bar widget.

    Contains navigation buttons, input field for SZP URLs and a Go button.
    """

    # Signal emitted when user clicks Go or presses Enter
    navigate_requested = Signal(str)
    # Signal emitted when user clicks back button
    back_requested = Signal()
    # Signal emitted when user clicks forward button
    forward_requested = Signal()

    def __init__(self, parent=None):
        """
        Initialize the address bar.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.setMaximumHeight(Sizes.ADDRESSBAR_HEIGHT)

        # Create layout
        layout = QHBoxLayout()
        layout.setContentsMargins(Sizes.MARGIN_SMALL, Sizes.MARGIN_SMALL, Sizes.MARGIN_SMALL, Sizes.MARGIN_SMALL)
        layout.setSpacing(Sizes.MARGIN_NORMAL)

        # Back button
        self.back_button = QPushButton("◀")
        self.back_button.setMaximumWidth(35)
        self.back_button.setToolTip("Back (Cmd+[)")
        self.back_button.clicked.connect(self._on_back_clicked)
        self.back_button.setEnabled(False)
        layout.addWidget(self.back_button)

        # Forward button
        self.forward_button = QPushButton("▶")
        self.forward_button.setMaximumWidth(35)
        self.forward_button.setToolTip("Forward (Cmd+])")
        self.forward_button.clicked.connect(self._on_forward_clicked)
        self.forward_button.setEnabled(False)
        layout.addWidget(self.forward_button)

        # URL input field
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Enter SZP URL (e.g., szp://localhost:9042/welcome)")
        self.url_input.returnPressed.connect(self._on_return_pressed)
        self.url_input.setStyleSheet(Stylesheets.get_addressbar_stylesheet())
        layout.addWidget(self.url_input)

        # Go button
        self.go_button = QPushButton("Go")
        self.go_button.setMaximumWidth(60)
        self.go_button.clicked.connect(self._on_go_clicked)
        layout.addWidget(self.go_button)

        self.setLayout(layout)
        log.debug("AddressBar created", "AddressBar")

    def _on_return_pressed(self):
        """Handle Enter key press in URL input field."""
        self._emit_navigate()

    def _on_go_clicked(self):
        """Handle Go button click."""
        self._emit_navigate()
    
    def _on_back_clicked(self):
        """Handle Back button click."""
        log.debug("Back button clicked", "AddressBar")
        self.back_requested.emit()
    
    def _on_forward_clicked(self):
        """Handle Forward button click."""
        log.debug("Forward button clicked", "AddressBar")
        self.forward_requested.emit()

    def _emit_navigate(self):
        """Emit the navigate_requested signal with the current URL."""
        url = self.url_input.text().strip()
        if url:
            log.debug(f"Navigate requested to: {url}", "AddressBar")
            self.navigate_requested.emit(url)

    def set_url(self, url: str):
        """
        Set the URL in the address bar.

        Args:
            url: The URL to display
        """
        self.url_input.setText(url)

    def get_url(self) -> str:
        """
        Get the current URL from the address bar.

        Returns:
            The URL text
        """
        return self.url_input.text()
    
    def update_navigation_buttons(self, can_back: bool, can_forward: bool):
        """
        Update the enabled state of navigation buttons.
        
        Args:
            can_back: Whether back navigation is possible
            can_forward: Whether forward navigation is possible
        """
        self.back_button.setEnabled(can_back)
        self.forward_button.setEnabled(can_forward)


class ContentView(QPlainTextEdit):
    """
    Custom content view widget.

    Displays the body of SZP responses.
    """

    def __init__(self, parent=None):
        """
        Initialize the content view.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.setReadOnly(True)
        self.setStyleSheet(Stylesheets.get_content_view_stylesheet())

        # Set monospace font
        font = QFont("Monaco", Sizes.FONT_SIZE_NORMAL)
        font.setFixedPitch(True)
        self.setFont(font)

        # Initial message
        self.set_initial_message()
        log.debug("ContentView created", "ContentView")

    def set_initial_message(self):
        """Display the initial welcome message."""
        message = """╔═══════════════════════════════════════════════════════╗
║            Welcome to SzarkWeb Browser! 🚀            ║
╚═══════════════════════════════════════════════════════╝

This is a minimalist browser for the SZP (Szark Protocol).

To get started:
1. Enter a URL in the address bar above
2. Try: szp://localhost:9042/welcome
3. Press Enter or click "Go"

Protocol: SZP/1.0
Standard Port: 9042

The demo server is running and ready to accept connections.

Documentation:
• SZP is a text-based protocol similar to HTTP
• URL format: szp://host:port/path
• Supports standard HTTP-like methods (GET, POST, etc.)

Enjoy exploring! 📡
"""
        self.setPlainText(message)

    def set_loading_message(self):
        """Display a loading message."""
        self.setPlainText("⏳ Loading...")

    def set_content(self, content: str):
        """
        Set the content to display.

        Args:
            content: The content text
        """
        self.setPlainText(content)

    def set_error_message(self, error: str):
        """
        Display an error message.

        Args:
            error: The error message
        """
        self.setPlainText(f"❌ Error:\n\n{error}")


class StatusBar(QWidget):
    """
    Custom status bar widget.

    Shows status code, message, and connection status.
    """

    def __init__(self, parent=None):
        """
        Initialize the status bar.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.setMaximumHeight(Sizes.STATUSBAR_HEIGHT)

        # Create layout
        layout = QHBoxLayout()
        layout.setContentsMargins(Sizes.MARGIN_NORMAL, Sizes.MARGIN_SMALL, Sizes.MARGIN_NORMAL, Sizes.MARGIN_SMALL)
        layout.setSpacing(Sizes.MARGIN_LARGE)

        # Status code label
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet(f"color: {Colors.TEXT_SECONDARY};")
        layout.addWidget(self.status_label)

        # Connection status label
        self.connection_label = QLabel("● Ready")
        self.connection_label.setStyleSheet(f"color: {Colors.STATUS_OK};")
        self.connection_label.setMaximumWidth(100)
        layout.addStretch()
        layout.addWidget(self.connection_label)

        self.setLayout(layout)
        self.setStyleSheet(Stylesheets.get_statusbar_stylesheet())
        log.debug("StatusBar created", "StatusBar")

    def set_status(self, status_code: int, status_text: str):
        """
        Set the status information.

        Args:
            status_code: HTTP-like status code
            status_text: Status text (e.g., "OK", "Not Found")
        """
        self.status_label.setText(f"{status_code} {status_text}")
        log.debug(f"Status updated: {status_code} {status_text}", "StatusBar")

    def set_loading(self):
        """Set the status to loading."""
        self.status_label.setText("Loading...")
        self.connection_label.setText("● Connecting...")
        self.connection_label.setStyleSheet(f"color: {Colors.STATUS_WARNING};")

    def set_ready(self):
        """Set the status to ready."""
        self.status_label.setText("Ready")
        self.connection_label.setText("● Ready")
        self.connection_label.setStyleSheet(f"color: {Colors.STATUS_OK};")

    def set_error(self, error_msg: str):
        """
        Set error status.

        Args:
            error_msg: The error message
        """
        self.status_label.setText(f"Error: {error_msg}")
        self.connection_label.setText("● Error")
        self.connection_label.setStyleSheet(f"color: {Colors.STATUS_ERROR};")
