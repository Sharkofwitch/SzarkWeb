"""
Tab Bar Widget for multi-tab browsing.

Manages multiple tabs with close buttons and new tab functionality.
"""

from typing import List, Optional
from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QScrollArea,
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont

from szarkweb.ui.theme import Colors, Sizes
from szarkweb.utils.logger import log


class Tab(QWidget):
    """Individual tab widget."""

    # Signals
    clicked = Signal(str)  # tab_id
    close_requested = Signal(str)  # tab_id

    def __init__(self, tab_id: str, title: str, parent=None):
        """
        Initialize a tab.

        Args:
            tab_id: Unique identifier for the tab
            title: Display title
            parent: Parent widget
        """
        super().__init__(parent)
        self.tab_id = tab_id
        self._is_active = False

        # Create layout
        layout = QHBoxLayout()
        layout.setContentsMargins(8, 4, 4, 4)
        layout.setSpacing(6)

        # Tab title label
        self.title_label = QLabel(title)
        self.title_label.setMaximumWidth(150)
        self.title_label.setStyleSheet(f"color: {Colors.TEXT_SECONDARY};")
        layout.addWidget(self.title_label)

        # Close button
        self.close_btn = QPushButton("×")
        self.close_btn.setMaximumWidth(20)
        self.close_btn.setMaximumHeight(20)
        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                border: none;
                color: {Colors.TEXT_MUTED};
                font-size: 16pt;
                padding: 0;
            }}
            QPushButton:hover {{
                color: {Colors.STATUS_ERROR};
                background: {Colors.TERTIARY_BG};
                border-radius: 10px;
            }}
        """)
        self.close_btn.clicked.connect(lambda: self.close_requested.emit(self.tab_id))
        layout.addWidget(self.close_btn)

        self.setLayout(layout)
        self.setMaximumWidth(200)
        self.setMinimumWidth(100)
        self._update_style()

    def mousePressEvent(self, event):
        """Handle mouse click on tab."""
        self.clicked.emit(self.tab_id)
        super().mousePressEvent(event)

    def set_active(self, active: bool):
        """
        Set tab active state.

        Args:
            active: Whether tab is active
        """
        self._is_active = active
        self._update_style()

    def set_title(self, title: str):
        """
        Update tab title.

        Args:
            title: New title
        """
        self.title_label.setText(title)

    def _update_style(self):
        """Update tab styling based on active state."""
        if self._is_active:
            bg_color = Colors.TERTIARY_BG
            text_color = Colors.TEXT_PRIMARY
        else:
            bg_color = Colors.SECONDARY_BG
            text_color = Colors.TEXT_SECONDARY

        self.setStyleSheet(f"""
            Tab {{
                background: {bg_color};
                border: 1px solid {Colors.TERTIARY_BG};
                border-bottom: none;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
            }}
            Tab:hover {{
                background: {Colors.TERTIARY_BG};
            }}
        """)
        self.title_label.setStyleSheet(f"color: {text_color};")


class TabBar(QWidget):
    """
    Tab bar widget for managing multiple tabs.

    Displays tabs horizontally with scroll support.
    """

    # Signals
    tab_changed = Signal(str)  # new_tab_id
    tab_closed = Signal(str)  # closed_tab_id
    new_tab_requested = Signal()

    def __init__(self, parent=None):
        """
        Initialize the tab bar.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.tabs: List[Tab] = []
        self.active_tab_id: Optional[str] = None

        # Create layout
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Scroll area for tabs
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setMaximumHeight(35)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                background: {Colors.SECONDARY_BG};
                border: none;
                border-bottom: 1px solid {Colors.TERTIARY_BG};
            }}
        """)

        # Container for tabs
        self.tab_container = QWidget()
        self.tab_layout = QHBoxLayout()
        self.tab_layout.setContentsMargins(5, 5, 5, 0)
        self.tab_layout.setSpacing(2)
        self.tab_layout.addStretch()
        self.tab_container.setLayout(self.tab_layout)

        scroll.setWidget(self.tab_container)
        main_layout.addWidget(scroll, 1)

        # New tab button
        new_tab_btn = QPushButton("+")
        new_tab_btn.setMaximumWidth(30)
        new_tab_btn.setMaximumHeight(30)
        new_tab_btn.setToolTip("New Tab (Cmd+T)")
        new_tab_btn.setStyleSheet(f"""
            QPushButton {{
                background: {Colors.SECONDARY_BG};
                border: 1px solid {Colors.TERTIARY_BG};
                border-radius: 4px;
                color: {Colors.TEXT_PRIMARY};
                font-size: 16pt;
                margin: 2px 5px;
            }}
            QPushButton:hover {{
                background: {Colors.TERTIARY_BG};
            }}
        """)
        new_tab_btn.clicked.connect(self.new_tab_requested.emit)
        main_layout.addWidget(new_tab_btn)

        self.setLayout(main_layout)
        self.setMaximumHeight(40)
        log.debug("TabBar created", "TabBar")

    def add_tab(self, tab_id: str, title: str) -> str:
        """
        Add a new tab.

        Args:
            tab_id: Unique identifier
            title: Tab title

        Returns:
            The tab_id of the created tab
        """
        tab = Tab(tab_id, title)
        tab.clicked.connect(self._on_tab_clicked)
        tab.close_requested.connect(self._on_tab_close_requested)

        # Insert before stretch
        self.tab_layout.insertWidget(len(self.tabs), tab)
        self.tabs.append(tab)

        log.debug(f"Tab added: {tab_id}", "TabBar")
        return tab_id

    def remove_tab(self, tab_id: str):
        """
        Remove a tab.

        Args:
            tab_id: Tab to remove
        """
        for i, tab in enumerate(self.tabs):
            if tab.tab_id == tab_id:
                self.tab_layout.removeWidget(tab)
                tab.deleteLater()
                self.tabs.pop(i)
                log.debug(f"Tab removed: {tab_id}", "TabBar")
                break

    def set_active_tab(self, tab_id: str):
        """
        Set which tab is active.

        Args:
            tab_id: Tab to activate
        """
        self.active_tab_id = tab_id
        for tab in self.tabs:
            tab.set_active(tab.tab_id == tab_id)

    def update_tab_title(self, tab_id: str, title: str):
        """
        Update a tab's title.

        Args:
            tab_id: Tab to update
            title: New title
        """
        for tab in self.tabs:
            if tab.tab_id == tab_id:
                tab.set_title(title)
                break

    def _on_tab_clicked(self, tab_id: str):
        """Handle tab click."""
        self.set_active_tab(tab_id)
        self.tab_changed.emit(tab_id)

    def _on_tab_close_requested(self, tab_id: str):
        """Handle tab close request."""
        # Don't allow closing last tab
        if len(self.tabs) > 1:
            self.tab_closed.emit(tab_id)
        else:
            log.debug("Cannot close last tab", "TabBar")
