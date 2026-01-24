# Changelog

All notable changes to SzarkWeb are documented in this file.

## [0.2.0] - 2026-01-24

### Added
- **Multi-Tab Browsing System**
  - Tab bar with visual tabs at the top of the window
  - Create new tabs with `Cmd+T` or `+` button
  - Close tabs with `Cmd+W` or `×` button
  - Each tab maintains independent navigation history
  - Dynamic tab titles based on loaded URL
  - Minimum 1 tab must always be open

- **Extended SZP Protocol Methods**
  - POST method for creating resources
  - PUT method for updating resources
  - DELETE method for removing resources
  - RESTful API demo at `/api/data` (in-memory data store)
  - Server returns appropriate status codes (201, 404, 405)

- **Innovative Domain System**
  - 5 thematic content domains with rich formatting:
    - `szp.news/` – Tech News & Updates
    - `szp.dev/` – Developer Resources
    - `szp.art/` – ASCII Art & Creative Content
    - `szp.data/` – Statistics & Analytics
    - `szp.social/` – Community Feed
  - Domain-based routing via Host headers
  - Virtual domains route to localhost while preserving Host header
  - Each domain has multiple pre-formatted content items
  - Items accessible via `/item/<item-id>` paths

- **New Modules**
  - `szarkweb/ui/tab_bar.py` – Tab management widget
  - `szarkweb/protocol/domain_content.py` – Content provider

- **Keyboard Shortcuts**
  - `Cmd+T` – Create new tab
  - `Cmd+W` – Close current tab
  - `Cmd+[` – Navigate back (existing)
  - `Cmd+]` – Navigate forward (existing)

- **Testing**
  - Comprehensive test suite (`test_v02_features.py`)
  - Tests for domains, routing, tabs, keybinds, REST methods

### Changed
- **UI Layer**
  - MainWindow completely refactored for multi-tab support
  - Address bar and content view now stacked per tab
  - Tab switching with visual feedback
  - Status bar available globally

- **Protocol Layer**
  - SzpClient now supports virtual domain routing
  - SzpServerHandler extended with domain routing
  - Server handler shared content provider across requests

- **Architecture**
  - Improved separation between tab management and content display
  - Cleaner API for tab operations

### Fixed
- Domain URLs now correctly route to localhost while preserving Host header
- Tab API returns tab_id string instead of Tab widget instance
- All keyboard shortcuts properly registered with QShortcut
- Host header correctly set in client requests

### Technical Details
- ~1500 lines of code added
- Tab system: ~250 lines
- Domain content provider: ~400 lines
- Server extensions: ~150 lines  
- UI enhancements: ~700 lines
- Comprehensive test coverage

## [0.1.0] - 2026-01-24

### Added
- **Initial Release**
  - Basic SZP protocol client and server
  - Address bar for URL input
  - Content viewer for responses
  - Status bar with connection feedback
  - Navigation history tracking
  - Back/Forward navigation with Cmd+[/] shortcuts
  - Dark modern UI theme
  - Multi-threaded demo server
  - Basic demo endpoints:
    - `/` – Root directory
    - `/welcome` – Introduction
    - `/time` – Server time
    - `/echo` – Echo service
  - Clean modular architecture
  - Type hints and comprehensive docstrings
  - Colored logging system
  - Full error handling

### Features
- GET method only for initial version
- Single tab browsing
- localhost connections
- In-memory navigation history
- Dark theme with subtle gradients

---

## Version Summary

| Version | Date | Features | Status |
|---------|------|----------|--------|
| v0.2.0 | 2026-01-24 | Multi-tabs, Extended protocol, Domains | ✅ Stable |
| v0.1.0 | 2026-01-24 | Initial release with basic browsing | ✅ Stable |

---

## Future Roadmap

### Planned for Future Releases
- [ ] UI request body editor for POST/PUT
- [ ] Method selector dropdown (GET/POST/PUT/DELETE)
- [ ] Bookmarks and favorites system
- [ ] History dropdown menu
- [ ] Tab persistence across sessions
- [ ] Search in page (Cmd+F)
- [ ] Binary content support (images, files)
- [ ] Download manager
- [ ] Plugin/extension system
- [ ] Response caching
- [ ] Custom domain registration
- [ ] Cookie and session support

---

## Notes

- All versions from v0.1.0 onwards include comprehensive tests
- SZP protocol remains stable at v1.0
- All features are fully functional and tested
- Code maintains high quality standards (type hints, docstrings, logging)
