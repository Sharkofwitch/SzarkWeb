"""
Main window for SzarkWeb.

Contains the address bar, content view, and status bar.
"""

from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QStackedWidget
from PySide6.QtCore import QThread, Signal, QObject, Qt
from PySide6.QtGui import QIcon, QKeySequence, QShortcut

from szarkweb.ui.widgets import AddressBar, ContentView, StatusBar
from szarkweb.ui.tab_bar import TabBar
from szarkweb.ui.theme import Stylesheets, Sizes, Colors
from szarkweb.core.controller import AppController
from szarkweb.core.models import SzpResponse, Tab as TabModel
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
        
        # Tab management
        self.tabs = {}  # tab_id -> {"content": ContentView, "address_bar": AddressBar, "url": str}
        self.active_tab_id = None
        self.tab_counter = 0

        # Create central widget and layout
        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Create and add tab bar
        self.tab_bar = TabBar()
        self.tab_bar.tab_changed.connect(self._on_tab_changed)
        self.tab_bar.tab_closed.connect(self._on_tab_closed)
        self.tab_bar.new_tab_requested.connect(self._on_new_tab_requested)
        layout.addWidget(self.tab_bar)

        # Create and add address bar
        self.address_bar_container = QStackedWidget()
        layout.addWidget(self.address_bar_container)

        # Create and add content view container (stacked widget for multiple tabs)
        self.content_container = QStackedWidget()
        layout.addWidget(self.content_container, 1)  # Take up remaining space

        # Create and add status bar
        self.status_bar_widget = StatusBar()
        layout.addWidget(self.status_bar_widget)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # Apply stylesheet
        self.setStyleSheet(Stylesheets.get_main_stylesheet())

        # Setup keyboard shortcuts
        self._setup_shortcuts()
        
        # Create initial tab
        self._create_new_tab("Welcome")

        log.info("MainWindow created successfully", "MainWindow")

    def _setup_shortcuts(self):
        """Setup keyboard shortcuts for navigation."""
        # Back: Cmd+[ on macOS, Alt+Left on other platforms
        back_shortcut = QShortcut(QKeySequence("Cmd+["), self)
        back_shortcut.activated.connect(self._on_back_requested)
        
        # Forward: Cmd+] on macOS, Alt+Right on other platforms
        forward_shortcut = QShortcut(QKeySequence("Cmd+]"), self)
        forward_shortcut.activated.connect(self._on_forward_requested)
        
        # New Tab: Cmd+T
        new_tab_shortcut = QShortcut(QKeySequence("Cmd+T"), self)
        new_tab_shortcut.activated.connect(self._on_new_tab_requested)
        
        # Close Tab: Cmd+W
        close_tab_shortcut = QShortcut(QKeySequence("Cmd+W"), self)
        close_tab_shortcut.activated.connect(lambda: self._on_tab_closed(self.active_tab_id) if self.active_tab_id else None)
        
        log.info("Keyboard shortcuts configured", "MainWindow")
    
    def _create_new_tab(self, title: str = "New Tab", url: str = "") -> str:
        """
        Create a new tab.
        
        Args:
            title: Tab title
            url: Initial URL (optional)
            
        Returns:
            New tab ID
        """
        tab_id = f"tab-{self.tab_counter}"
        self.tab_counter += 1
        
        # Create address bar for this tab
        address_bar = AddressBar()
        address_bar.navigate_requested.connect(self._on_navigate_requested)
        address_bar.back_requested.connect(self._on_back_requested)
        address_bar.forward_requested.connect(self._on_forward_requested)
        
        # Create content view for this tab
        content_view = ContentView()
        
        # Add to containers
        self.address_bar_container.addWidget(address_bar)
        self.content_container.addWidget(content_view)
        
        # Store tab data
        self.tabs[tab_id] = {
            "content": content_view,
            "address_bar": address_bar,
            "url": url,
            "title": title
        }
        
        # Add to tab bar
        self.tab_bar.add_tab(tab_id, title)
        
        # Switch to new tab
        self._switch_to_tab(tab_id)
        
        log.info(f"Created new tab: {tab_id}", "MainWindow")
        return tab_id
    
    def _switch_to_tab(self, tab_id: str):
        """Switch to a different tab."""
        if tab_id not in self.tabs:
            return
        
        self.active_tab_id = tab_id
        tab_data = self.tabs[tab_id]
        
        # Switch stacked widgets
        self.address_bar_container.setCurrentWidget(tab_data["address_bar"])
        self.content_container.setCurrentWidget(tab_data["content"])
        
        # Update tab bar
        self.tab_bar.set_active_tab(tab_id)
        
        # Update navigation buttons
        self._update_navigation_buttons()
        
        log.debug(f"Switched to tab: {tab_id}", "MainWindow")
    
    def _on_tab_changed(self, tab_id: str):
        """Handle tab change event."""
        self._switch_to_tab(tab_id)
    
    def _on_tab_closed(self, tab_id: str):
        """Handle tab close event."""
        if tab_id not in self.tabs or len(self.tabs) <= 1:
            log.debug("Cannot close last tab or invalid tab", "MainWindow")
            return
        
        # Remove tab
        tab_data = self.tabs[tab_id]
        
        # Remove widgets
        self.address_bar_container.removeWidget(tab_data["address_bar"])
        self.content_container.removeWidget(tab_data["content"])
        tab_data["address_bar"].deleteLater()
        tab_data["content"].deleteLater()
        
        # Remove from tabs dict
        del self.tabs[tab_id]
        
        # Remove from tab bar
        self.tab_bar.remove_tab(tab_id)
        
        # Switch to another tab if this was active
        if self.active_tab_id == tab_id:
            # Switch to first available tab
            next_tab = list(self.tabs.keys())[0]
            self._switch_to_tab(next_tab)
        
        log.info(f"Closed tab: {tab_id}", "MainWindow")
    
    def _on_new_tab_requested(self):
        """Handle new tab request."""
        self._create_new_tab("New Tab", "")
    
    def _get_current_address_bar(self) -> AddressBar:
        """Get address bar of current tab."""
        if self.active_tab_id:
            return self.tabs[self.active_tab_id]["address_bar"]
        return None
    
    def _get_current_content_view(self) -> ContentView:
        """Get content view of current tab."""
        if self.active_tab_id:
            return self.tabs[self.active_tab_id]["content"]
        return None
    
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
        address_bar = self._get_current_address_bar()
        if address_bar:
            address_bar.update_navigation_buttons(can_back, can_forward)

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
        address_bar = self._get_current_address_bar()
        content_view = self._get_current_content_view()
        
        if not address_bar or not content_view:
            return
        
        # Update address bar
        address_bar.set_url(url)

        # Update UI state
        content_view.set_loading_message()
        self.status_bar_widget.set_loading()
        
        # Update tab title
        if self.active_tab_id:
            self.tab_bar.update_tab_title(self.active_tab_id, "Loading...")
        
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
        content_view = self._get_current_content_view()
        address_bar = self._get_current_address_bar()
        
        if not content_view or not address_bar:
            return
        
        # Update content view
        content_view.set_content(response.body)
        
        # Update status bar
        self.status_bar_widget.set_status(response.status_code, response.status_text)
        self.status_bar_widget.set_ready()
        
        # Update tab title
        if self.active_tab_id:
            # Extract title from URL or use status
            url = address_bar.get_url()
            title = url.split("/")[-1] or url.split("//")[-1].split("/")[0]
            if len(title) > 20:
                title = title[:17] + "..."
            self.tab_bar.update_tab_title(self.active_tab_id, title)
        
        # Update controller history
        from szarkweb.core.models import HistoryEntry
        history_entry = HistoryEntry(
            url=address_bar.get_url(),
            title=f"{response.status_code} {response.status_text}",
            status_code=response.status_code,
        )
        self.controller.state.add_to_history(history_entry)
    
    def _handle_error(self, error_msg):
        """Handle error in main thread."""
        content_view = self._get_current_content_view()
        if content_view:
            content_view.set_error_message(error_msg)
        self.status_bar_widget.set_error(error_msg)
        
        # Update tab title
        if self.active_tab_id:
            self.tab_bar.update_tab_title(self.active_tab_id, "Error")

    def load_initial_page(self, url: str = "szp://localhost:9042/welcome"):
        """
        Load an initial page when the window is shown.

        Args:
            url: The initial URL to load
        """
        log.info(f"Loading initial page: {url}", "MainWindow")
        
        address_bar = self._get_current_address_bar()
        content_view = self._get_current_content_view()
        
        if not address_bar or not content_view:
            return
        
        address_bar.set_url(url)
        content_view.set_loading_message()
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
