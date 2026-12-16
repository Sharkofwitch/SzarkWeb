# SzarkWeb

A minimalist desktop browser, written in Python with PySide6, for **SZP
(Szark Protocol)** — a custom text-based protocol modelled on HTTP. The
repo contains both the browser and a built-in demo server, so the whole
ecosystem runs locally. Current version: v0.2.0 (see
[CHANGELOG.md](CHANGELOG.md)).

## Features

- **Multi-tab browsing** — independent history and address bar per tab,
  `Cmd+T` / `Cmd+W` to open and close tabs, dynamic tab titles
- **Dark UI** — minimalist theme, responsive address bar and content
  viewer, status feedback, keyboard navigation (`Cmd+[` / `Cmd+]`)
- **Thematic demo domains**, routed by `Host` header:
  `szp://szp.news/`, `szp://szp.dev/`, `szp://szp.art/`,
  `szp://szp.data/`, `szp://szp.social/` — items via
  `szp://<domain>/item/<item-id>`
- **Extended protocol** — `GET`, `POST`, `PUT`, `DELETE`, with a REST-style
  demo API at `/api/data`
- **Built-in demo server** on `localhost:9042`, multi-threaded, with
  domain-based routing
- **Modular architecture** — protocol, UI and core layers, type-hinted code

## Quick start

Requirements: Python 3.10+ and PySide6.

```bash
git clone https://github.com/Sharkofwitch/SzarkWeb.git
cd SzarkWeb
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python run_szarkweb.py            # GUI + demo server
python run_szarkweb.py --no-server  # GUI only
python run_server.py --host localhost --port 9042  # server only
```

## Demo URLs

```
szp://localhost:9042/            # root & available endpoints
szp://localhost:9042/welcome     # welcome page
szp://localhost:9042/time        # current server time
szp://localhost:9042/echo        # echo service
szp://localhost:9042/domains     # list all domains
szp://szp.news/item/news-001     # specific article
szp://localhost:9042/api/data    # REST demo: list items
```

## The SZP protocol

Request:

```
REQUEST <method> <path> SZP/1.0
Header-Name: Value

[optional body]
```

Response:

```
RESPONSE <status_code> <status_text> SZP/1.0
Header-Name: Value
Content-Length: <n>

[response body]
```

Status codes follow HTTP conventions (`200`, `201`, `400`, `404`, `405`,
`500`). Domains use Host-based routing: the client sets the `Host` header
from the URL domain (`szp.news`, `szp.dev`, …) while connecting to the
local server, which routes on that header.

## Project structure

```
szarkweb/
├── protocol/   # SZP parser, TCP client, demo server, domain content
├── ui/         # main window, tab bar, widgets, theme
├── core/       # data models, controller
└── utils/      # logging
run_szarkweb.py       # main entry point
run_server.py         # server-only launcher
test_v02_features.py  # feature tests
```

## Tests

```bash
.venv/bin/python test_v02_features.py
```

## Troubleshooting

- **"Address already in use"** — something is already listening on port
  9042; stop it or start the server on another port
  (`python run_server.py --port 9999`).
- **GUI doesn't open** — check PySide6 is installed in the active
  environment (`pip install --upgrade PySide6`).
- **Connection refused** — make sure the server is running
  (`python run_server.py`) before starting the GUI with `--no-server`.
