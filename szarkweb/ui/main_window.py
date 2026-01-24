"""
Main window for SzarkWeb.

Contains the address bar, content view, and status bar.
"""

from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget
from PySide6.QtCore import QThread, Signal, QObject, Qt
from PySide6.QtGui import QIcon, QKeySequence, QShortcut

from szarkweb.ui.widgets import AddressBar, ContentView, StatusBar
from szarkweb.ui.theme import Stylesheets, Sizes, Colors
from szarkweb.core.controller import AppController
from szarkweb.core.models import SzpResponse
from szarkweb.utils.logger import log


class NavigationWorker(QObject):
    """
    Worker for non-blocking network requests.
    
    This allows the UI to remain responsive while fetching data.
    """

    finished = Signal()
    response_received = Signal(object)  # SzpResponse
    error_occurred = Signal(str)

    def __init__(self, url: str):
        """
        Initialize the navigation worker.

        Args:
            url: The URL to navigate to
        """
        super().__init__()
        self.url = url

    def run(self):
        """Execute the navigation."""
        from szarkweb.protocol.szp_client import SzpClient
        
        client = SzpClient(timeout=5)
        response = client.fetch(self.url)
        
        if response:
            self.response_received.emit(response)
        else:
            self.error_occurred.emit("Failed to fetch resource")
        
        self.finished.emit()


class MainWindow(QMainWindow):
    """
    Main application window for SzarkWeb.

    Contains:
    - Address bar for entering SZP URLs
    - Content view for displaying responses
    - Status bar for showing connection status
    """

    def __init__(self):
        """Initialize the main window."""
        super().__init__()

        self.setWindowTitle("SzarkWeb - SZP Browser")
        self.setMinimumWidth(Sizes.WINDOW_MIN_WIDTH)
        self.setMinimumHeight(Sizes.WINDOW_MIN_HEIGHT)

        # Initialize controller
        self.controller = AppController()
        log.info("MainWindow controller initialized", "MainWindow")
        
        # Keep track of active threads
        self.active_threads = []

        # Create central widget and layout
        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Create and add address bar
        self.address_bar = AddressBar()
        self.address_bar.navigate_requested.connect(self._on_navigate_requested)
        self.address_bar.back_requested.connect(self._on_back_requested)
        self.address_bar.forward_requested.connect(self._on_forward_requested)
        layout.addWidget(self.address_bar)

        # Create and add content view
        self.content_view = ContentView()
        layout.addWidget(self.content_view, 1)  # Take up remaining space

        # Create and add status bar
        self.status_bar_widget = StatusBar()
        layout.addWidget(self.status_bar_widget)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # Apply stylesheet
        self.setStyleSheet(Stylesheets.get_main_stylesheet())

        # Setup keyboard shortcuts
        self._setup_shortcuts()

        log.info("MainWindow created successfully", "MainWindow")

    def _setup_shortcuts(self):
        """Setup keyboard shortcuts for navigation."""
        # Back: Cmd+[ on macOS, Alt+Left on other platforms
        back_shortcut = QShortcut(QKeySequence("Cmd+["), self)
        back_shortcut.activated.connect(self._on_back_requested)
        
        # Forward: Cmd+] on macOS, Alt+Right on other platforms
        forward_shortcut = QShortcut(QKeySequence("Cmd+]"), self)
        forward_shortcut.activated.connect(self._on_forward_requested)
        
        log.info("Keyboard shortcuts configured", "MainWindow")
    
    def _on_back_requested(self):
        """Handle back navigation request."""
        url = self.controller.navigate_back()
        if url:
            self._navigate_to_url(url, add_to_history=False)
            self._update_navigation_buttons()
    
    def _on_forward_requested(self):
        """Handle forward navigation request."""
        url = self.controller.navigate_forward()
        if url:
            self._navigate_to_url(url, add_to_history=False)
            self._update_navigation_buttons()
    
    def _update_navigation_buttons(self):
        """Update the state of navigation buttons."""
        can_back = self.controller.can_navigate_back()
        can_forward = self.controller.can_navigate_forward()
        self.address_bar.update_navigation_buttons(can_back, can_forward)

    def _on_navigate_requested(self, url: str):
        """
        Handle navigation request from the address bar.

        Args:
            url: The URL to navigate to
        """
        log.info(f"Navigation requested: {url}", "MainWindow")
        self._navigate_to_url(url, add_to_history=True)
    
    def _navigate_to_url(self, url: str, add_to_history: bool = True):
        """
        Navigate to a URL.
        
        Args:
            url: The URL to navigate to
            add_to_history: Whether to add this URL to navigation history
        """
        # Update address bar
        self.address_bar.set_url(url)

        # Update UI state
        self.content_view.set_loading_message()
        self.status_bar_widget.set_loading()
        
        # Add to navigation history if requested
        if add_to_history:
            self.controller.state.add_navigation_entry(url)
            self._update_navigation_buttons()

        # Perform navigation in background thread
        thread = QThread()
        worker = NavigationWorker(url)
        worker.moveToThread(thread)
        
        # Store references to prevent garbage collection
        self.active_threads.append((thread, worker))
        
        # Connect signals
        thread.started.connect(worker.run)
        worker.response_received.connect(self._handle_response)
        worker.error_occurred.connect(self._handle_error)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(lambda: self._cleanup_thread(thread, worker))
        thread.finished.connect(thread.deleteLater)
        
        thread.start()
    
    def _cleanup_thread(self, thread, worker):
        """Remove finished thread from active list."""
        try:
            self.active_threads.remove((thread, worker))
        except ValueError:
            pass
    
    def _handle_response(self, response):
        """Handle response in main thread."""
        # Update content view
        self.content_view.set_content(response.body)
        
        # Update status bar
        self.status_bar_widget.set_status(response.status_code, response.status_text)
        self.status_bar_widget.set_ready()
        
        # Update controller history
        from szarkweb.core.models import HistoryEntry
        history_entry = HistoryEntry(
            url=self.address_bar.get_url(),
            title=f"{response.status_code} {response.status_text}",
            status_code=response.status_code,
        )
        self.controller.state.add_to_history(history_entry)
    
    def _handle_error(self, error_msg):
        """Handle error in main thread."""
        self.content_view.set_error_message(error_msg)
        self.status_bar_widget.set_error(error_msg)

    def load_initial_page(self, url: str = "szp://localhost:9042/welcome"):
        """
        Load an initial page when the window is shown.

        Args:
            url: The initial URL to load
        """
        log.info(f"Loading initial page: {url}", "MainWindow")
        self.address_bar.set_url(url)
        self.content_view.set_loading_message()
        self.status_bar_widget.set_loading()

        # Perform navigation in background thread
        thread = QThread()
        worker = NavigationWorker(url)
        worker.moveToThread(thread)
        
        # Store references to prevent garbage collection
        self.active_threads.append((thread, worker))
        
        # Connect signals
        thread.started.connect(worker.run)
        worker.response_received.connect(self._handle_response)
        worker.error_occurred.connect(self._handle_error)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(lambda: self._cleanup_thread(thread, worker))
        thread.finished.connect(thread.deleteLater)
        
        thread.start()

    # TODO: Implement these features in future versions
    # def create_new_tab(self):
    #     """Create a new tab."""
    #     pass
    #
    # def close_tab(self, tab_id: str):
    #     """Close a tab."""
    #     pass
    #
    # def add_bookmark(self):
    #     """Add current page to bookmarks."""
    #     pass
    #
    # def show_history(self):
    #     """Show navigation history."""
    #     pass
    #
    # def show_settings(self):
    #     """Show application settings."""
    #     pass
