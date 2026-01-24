# 🚀 SzarkWeb - A Minimalist Browser for the SZP Protocol

**SzarkWeb** is a modern, native desktop application built in Python that serves as a browser for the **SZP (Szark Protocol)** – a custom text-based protocol similar to HTTP, optimized for the SzarkWeb ecosystem.

**Current Version:** v0.2.0 | **Status:** Stable ✅

## Features

### 📑 Multi-Tab Browsing (v0.2)
- Visualized tab bar with independent navigation per tab
- Create tabs with `Cmd+T` or the `+` button
- Close tabs with `Cmd+W` or the `×` button
- Each tab maintains separate history and address bar
- Dynamic tab titles based on loaded URL

### ✨ Modern Dark UI
- Sleek, minimalist dark theme with subtle gradients
- Responsive address bar and content viewer
- Real-time status feedback
- Smooth keyboard navigation

### 🌐 Innovative Domain System (v0.2)
Five thematic content domains with rich formatted content, all accessible and interactive:

- `szp://szp.news/` – Tech News & Updates
- `szp://szp.dev/` – Developer Resources & API Docs  
- `szp://szp.art/` – ASCII Art & Creative Content
- `szp://szp.data/` – Statistics & Analytics
- `szp://szp.social/` – Community Feed

Each domain features multiple content items accessible via:
```
szp://<domain>/item/<item-id>
```

### 🔌 Extended SZP Protocol (v0.2)
- **GET** – Retrieve resources
- **POST** – Create resources
- **PUT** – Update resources
- **DELETE** – Remove resources

RESTful API demo available at `/api/data`

### ⚡ Modular Architecture
- Clean separation of concerns (Protocol, UI, Core)
- Type-hinted code with Google-style docstrings
- Easy to extend and customize
- Colored logging for debugging

### 🎮 Built-in Demo Server
- Included SZP server on `localhost:9042`
- Domain-based routing via Host headers
- Multi-threaded request handling

## Quick Start

### Installation

**Requirements:** Python 3.10+, PySide6

```bash
# Navigate to project
cd SzarkWeb

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install PySide6
```

### Usage

**Start the full application (GUI + Server):**
```bash
python run_szarkweb.py
```

**Alternative modes:**
```bash
# GUI only (connect to external server)
python run_szarkweb.py --no-server

# Server only
python run_server.py --host localhost --port 9042
```

## Demo URLs to Try

### Standard Endpoints
```
szp://localhost:9042/              # Root & available endpoints
szp://localhost:9042/welcome       # Welcome page
szp://localhost:9042/time          # Current server time
szp://localhost:9042/echo          # Echo service
szp://localhost:9042/domains       # List all domains
```

### Domain Examples
```
szp://szp.news/                    # News feed
szp://szp.news/item/news-001       # Specific article
szp://szp.dev/                     # Developer resources
szp://szp.dev/item/dev-001         # Protocol specification
szp://szp.art/                     # ASCII art gallery
szp://szp.data/                    # Statistics
szp://szp.social/                  # Community feed
```

### REST API Examples
```
szp://localhost:9042/api/data              # List all items
szp://localhost:9042/api/data/item-1       # Get specific item
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Cmd+T` | New Tab |
| `Cmd+W` | Close Tab |
| `Cmd+[` | Navigate Back |
| `Cmd+]` | Navigate Forward |

## Project Structure

```
SzarkWeb/
├── szarkweb/                           # Main package
│   ├── protocol/
│   │   ├── szp_parser.py               # Request/Response parsing
│   │   ├── szp_client.py               # TCP client
│   │   ├── szp_server_stub.py          # Demo server
│   │   └── domain_content.py           # Domain content provider
│   ├── ui/
│   │   ├── main_window.py              # Main application window
│   │   ├── tab_bar.py                  # Multi-tab management
│   │   ├── widgets.py                  # UI components
│   │   └── theme.py                    # Styling & colors
│   ├── core/
│   │   ├── models.py                   # Data models
│   │   └── controller.py               # Application logic
│   └── utils/
│       └── logger.py                   # Logging utility
├── run_szarkweb.py                     # Main entry point
├── run_server.py                       # Server-only launcher
├── test_v02_features.py                # Feature tests
└── requirements.txt                    # Dependencies
```

## SZP Protocol

### Request Format
```
REQUEST <method> <path> SZP/1.0
Header-Name: Value

[optional body]
```

### Response Format
```
RESPONSE <status_code> <status_text> SZP/1.0
Header-Name: Value
Content-Length: <n>

[response body]
```

### Status Codes
- `200 OK` – Success
- `201 Created` – Resource created
- `404 Not Found` – Resource not found
- `400 Bad Request` – Invalid request
- `405 Method Not Allowed` – Method not supported
- `500 Internal Server Error` – Server error

## Domain System

### How It Works

Domains use **Host-based routing** via SZP headers:

```
REQUEST GET / SZP/1.0
Host: szp.news
```

The client automatically sets the correct Host header based on the URL domain. Virtual domains route to localhost while preserving the Host header for server-side routing.

### Available Domains

| Domain | Type | Examples |
|--------|------|----------|
| `szp.news` | Tech News | `news-001`: Protocol v1.0 |
| `szp.dev` | Developer Resources | `dev-001`: Protocol spec |
| `szp.art` | Creative Content | `art-001`: Digital Dreams |
| `szp.data` | Statistics | `data-001`: Adoption stats |
| `szp.social` | Community | `social-001`: Updates feed |

Browse any domain's feed to discover and click on individual items.

## Architecture

### Protocol Layer
- **szp_parser.py** – Binary protocol parsing
- **szp_client.py** – TCP client with Host header support
- **szp_server_stub.py** – Multi-threaded server with routing
- **domain_content.py** – Content provider for domains

### UI Layer
- **main_window.py** – Application orchestration & tabs
- **tab_bar.py** – Tab widget management
- **widgets.py** – Address bar, content view, status bar
- **theme.py** – Dark theme & styling

### Core Layer
- **models.py** – Request/response/history data models
- **controller.py** – Application logic & navigation

## Troubleshooting

### "Address already in use"
```bash
# Kill process on port 9042
lsof -i :9042 | grep LISTEN | awk '{print $2}' | xargs kill -9

# Or use a different port
python run_server.py --port 9999
```

### GUI doesn't open
```bash
# Ensure PySide6 is installed
pip install --upgrade PySide6
```

### Connection refused
Ensure server is running:
```bash
# Terminal 1
python run_server.py

# Terminal 2
python run_szarkweb.py --no-server
```

## Performance

- **Startup Time:** ~500ms
- **Network Response:** <100ms (LAN)
- **Memory Usage:** ~100-150 MB
- **Rendering:** Real-time updates with no blocking

## Testing

Run the comprehensive test suite:
```bash
.venv/bin/python test_v02_features.py
```

Tests cover:
- Domain content provider & routing
- URL parsing with Host headers
- Tab management
- Keyboard shortcuts
- Request parsing (GET/POST/PUT/DELETE)
- Server responses
- MainWindow integration

## Road Map

### Completed ✅
- [x] Multi-tab browsing system
- [x] Back/Forward navigation with keyboard shortcuts
- [x] Extended protocol methods (POST/PUT/DELETE)
- [x] Domain system with 5 themed domains
- [x] Rich formatted content
- [x] Test suite with all features

### Future Enhancements 📋
- [ ] Request body editor UI
- [ ] Method selector dropdown
- [ ] Bookmarks/Favorites system
- [ ] History dropdown menu
- [ ] Tab persistence on restart
- [ ] Search in page (Cmd+F)
- [ ] Binary content support
- [ ] Download manager
- [ ] Plugin system

## Extension Guide

### Adding a Custom Domain

1. Edit `szarkweb/protocol/domain_content.py`
2. Add domain to `DOMAINS` dict
3. Define content and items
4. Restart server

### Adding an API Endpoint

In `szarkweb/protocol/szp_server_stub.py`:

```python
def _handle_custom(request: SzpRequest) -> SzpResponse:
    """Handle /custom endpoint"""
    return SzpResponse(200, "OK", {}, "Custom content")
```

Then add route in `_route_request()`:
```python
elif path == "/custom":
    return self._handle_custom(request)
```

## Code Quality

✅ Type hints throughout  
✅ Comprehensive docstrings  
✅ Clean separation of concerns  
✅ Proper error handling  
✅ Colored logging system  
✅ Full test coverage  

## License

Open source for the SzarkWeb ecosystem. Use, modify, and distribute freely.

## Credits

Made with ❤️ for the SzarkWeb community.

---

**SzarkWeb v0.2.0** | SZP/1.0 Protocol | Python 3.10+ | PySide6

See [CHANGELOG.md](CHANGELOG.md) for version history.
