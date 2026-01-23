"""
SzarkWeb UI Theme - Color scheme and styling for the application.

Implements a modern dark theme with subtle gradients.
"""


class Colors:
    """Color palette for SzarkWeb."""

    # Main background colors
    MAIN_BG = "#0F0F10"              # Very dark gray/black
    SECONDARY_BG = "#18181B"         # Dark gray
    TERTIARY_BG = "#27272A"          # Medium-dark gray

    # Text colors
    TEXT_PRIMARY = "#FFFFFF"         # White
    TEXT_SECONDARY = "#A1A1A6"       # Light gray
    TEXT_MUTED = "#71717A"           # Medium gray

    # Accent colors (grayscale gradients)
    ACCENT_LIGHT = "#E4E4E7"         # Very light gray
    ACCENT_MEDIUM = "#D4D4D8"        # Light gray
    ACCENT_DARK = "#52525B"          # Dark gray

    # Status colors
    STATUS_OK = "#10B981"            # Green
    STATUS_ERROR = "#EF4444"         # Red
    STATUS_WARNING = "#F59E0B"       # Orange
    STATUS_INFO = "#3B82F6"          # Blue

    # Toolbar gradient (top to bottom)
    TOOLBAR_TOP = "#18181B"
    TOOLBAR_BOTTOM = "#101014"


class Gradients:
    """Gradient definitions for QSS stylesheets."""

    # Subtle vertical gradient for toolbar
    TOOLBAR_GRADIENT = (
        "qlineargradient(x1:0, y1:0, x2:0, y2:1, "
        "stop:0 {}, stop:1 {})".format(Colors.TOOLBAR_TOP, Colors.TOOLBAR_BOTTOM)
    )

    # Button hover gradient
    BUTTON_HOVER_GRADIENT = (
        "qlineargradient(x1:0, y1:0, x2:0, y2:1, "
        "stop:0 {}, stop:1 {})".format(Colors.SECONDARY_BG, Colors.TERTIARY_BG)
    )


class Sizes:
    """Size constants for UI elements."""

    # Window
    WINDOW_MIN_WIDTH = 1000
    WINDOW_MIN_HEIGHT = 600

    # Spacing
    MARGIN_SMALL = 5
    MARGIN_NORMAL = 10
    MARGIN_LARGE = 20

    # Heights
    TOOLBAR_HEIGHT = 50
    ADDRESSBAR_HEIGHT = 35
    STATUSBAR_HEIGHT = 30

    # Font sizes
    FONT_SIZE_SMALL = 10
    FONT_SIZE_NORMAL = 11
    FONT_SIZE_LARGE = 12
    FONT_MONOSPACE = "Monaco"  # or "Courier New" on Windows


class Stylesheets:
    """Predefined stylesheets for common widgets."""

    @staticmethod
    def get_main_stylesheet() -> str:
        """Get the main application stylesheet."""
        return f"""
        /* Main window */
        QMainWindow {{
            background-color: {Colors.MAIN_BG};
            color: {Colors.TEXT_PRIMARY};
        }}

        /* Central widget */
        QWidget {{
            background-color: {Colors.MAIN_BG};
            color: {Colors.TEXT_PRIMARY};
        }}

        /* Toolbars */
        QToolBar {{
            background: {Gradients.TOOLBAR_GRADIENT};
            border: none;
            border-bottom: 1px solid {Colors.TERTIARY_BG};
            spacing: {Sizes.MARGIN_NORMAL}px;
            padding: 5px;
        }}

        QToolBar::separator {{
            background-color: {Colors.TERTIARY_BG};
            width: 1px;
            margin: 0 5px;
        }}

        /* Labels and text */
        QLabel {{
            color: {Colors.TEXT_PRIMARY};
            background: transparent;
        }}

        /* Line edits (input fields) */
        QLineEdit {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_PRIMARY};
            border: 1px solid {Colors.TERTIARY_BG};
            border-radius: 4px;
            padding: 5px;
            font-size: {Sizes.FONT_SIZE_NORMAL}pt;
        }}

        QLineEdit:focus {{
            border: 1px solid {Colors.ACCENT_MEDIUM};
            background-color: {Colors.TERTIARY_BG};
        }}

        /* Push buttons */
        QPushButton {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_PRIMARY};
            border: 1px solid {Colors.TERTIARY_BG};
            border-radius: 4px;
            padding: 5px 15px;
            font-size: {Sizes.FONT_SIZE_NORMAL}pt;
            font-weight: bold;
        }}

        QPushButton:hover {{
            background: {Gradients.BUTTON_HOVER_GRADIENT};
            border: 1px solid {Colors.ACCENT_MEDIUM};
        }}

        QPushButton:pressed {{
            background-color: {Colors.TERTIARY_BG};
        }}

        /* Plain text edits (content area) */
        QPlainTextEdit {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_PRIMARY};
            border: 1px solid {Colors.TERTIARY_BG};
            border-radius: 0px;
            padding: 10px;
            font-size: {Sizes.FONT_SIZE_NORMAL}pt;
        }}

        QPlainTextEdit:focus {{
            border: 1px solid {Colors.ACCENT_MEDIUM};
            background-color: {Colors.TERTIARY_BG};
        }}

        /* Status bar */
        QStatusBar {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_PRIMARY};
            border-top: 1px solid {Colors.TERTIARY_BG};
            padding: 2px 5px;
        }}

        QStatusBar::item {{
            border: none;
        }}

        /* Scroll bars */
        QScrollBar:vertical {{
            background-color: {Colors.SECONDARY_BG};
            width: 12px;
            border: none;
        }}

        QScrollBar::handle:vertical {{
            background-color: {Colors.TERTIARY_BG};
            border-radius: 6px;
            min-height: 20px;
        }}

        QScrollBar::handle:vertical:hover {{
            background-color: {Colors.ACCENT_DARK};
        }}

        QScrollBar:horizontal {{
            background-color: {Colors.SECONDARY_BG};
            height: 12px;
            border: none;
        }}

        QScrollBar::handle:horizontal {{
            background-color: {Colors.TERTIARY_BG};
            border-radius: 6px;
            min-width: 20px;
        }}

        QScrollBar::handle:horizontal:hover {{
            background-color: {Colors.ACCENT_DARK};
        }}
        """

    @staticmethod
    def get_addressbar_stylesheet() -> str:
        """Get stylesheet for the address bar."""
        return f"""
        QLineEdit {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_PRIMARY};
            border: 1px solid {Colors.TERTIARY_BG};
            border-radius: 4px;
            padding: 5px 8px;
            font-size: {Sizes.FONT_SIZE_NORMAL}pt;
            font-family: 'Monaco', monospace;
        }}

        QLineEdit:focus {{
            border: 1px solid {Colors.ACCENT_LIGHT};
            background-color: {Colors.TERTIARY_BG};
        }}
        """

    @staticmethod
    def get_content_view_stylesheet() -> str:
        """Get stylesheet for the content view."""
        return f"""
        QPlainTextEdit {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_PRIMARY};
            border: none;
            padding: 15px;
            font-size: {Sizes.FONT_SIZE_NORMAL}pt;
            font-family: 'Monaco', monospace;
        }}

        QPlainTextEdit:focus {{
            background-color: {Colors.TERTIARY_BG};
        }}
        """

    @staticmethod
    def get_statusbar_stylesheet() -> str:
        """Get stylesheet for the status bar."""
        return f"""
        QStatusBar {{
            background-color: {Colors.SECONDARY_BG};
            color: {Colors.TEXT_SECONDARY};
            border-top: 1px solid {Colors.TERTIARY_BG};
            padding: 3px 5px;
            font-size: {Sizes.FONT_SIZE_SMALL}pt;
        }}
        """
