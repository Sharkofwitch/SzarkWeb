<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-v2-dark.svg"><img src="assets/readme/hero-v2-light.svg" width="100%" alt="SzarkWeb — a minimalist browser for the SZP protocol"></picture>

<p align="center"><sub>v0.2.0 · [CHANGELOG.md](CHANGELOG.md) · Demo server on `localhost:9042`</sub></p>

A minimalist desktop browser, written in Python with PySide6, for **SZP (Szark Protocol)** — a custom text-based protocol modelled on HTTP. SzarkWeb is a **protocol experiment**: a small, readable playground for how a browser, a wire format and a server fit together — not a replacement for HTTP(S) and not a hardened, production-grade stack. The repo contains both the browser and a built-in demo server, so the whole ecosystem runs locally. Current version: v0.2.0 (see [CHANGELOG.md](CHANGELOG.md)).

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/divider-v2-dark.svg"><img src="assets/readme/divider-v2-light.svg" width="100%" alt="Divider"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/section-01-features-v2-dark.svg"><img src="assets/readme/section-01-features-v2-light.svg" width="100%" alt="01 · Features"></picture>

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

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/divider-v2-dark.svg"><img src="assets/readme/divider-v2-light.svg" width="100%" alt="Divider"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/section-02-quick-start-v2-dark.svg"><img src="assets/readme/section-02-quick-start-v2-light.svg" width="100%" alt="02 · Quick start"></picture>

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

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/stack-v2-dark.svg"><img src="assets/readme/stack-v2-light.svg" width="100%" alt="Tech stack"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/divider-v2-dark.svg"><img src="assets/readme/divider-v2-light.svg" width="100%" alt="Divider"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/section-03-demo-urls-v2-dark.svg"><img src="assets/readme/section-03-demo-urls-v2-light.svg" width="100%" alt="03 · Demo URLs"></picture>

```
szp://localhost:9042/            # root & available endpoints
szp://localhost:9042/welcome     # welcome page
szp://localhost:9042/time        # current server time
szp://localhost:9042/echo        # echo service
szp://localhost:9042/domains     # list all domains
szp://szp.news/item/news-001     # specific article
szp://localhost:9042/api/data    # REST demo: list items
```

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/divider-v2-dark.svg"><img src="assets/readme/divider-v2-light.svg" width="100%" alt="Divider"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/section-04-the-szp-protocol-v2-dark.svg"><img src="assets/readme/section-04-the-szp-protocol-v2-light.svg" width="100%" alt="04 · The SZP protocol"></picture>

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

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/divider-v2-dark.svg"><img src="assets/readme/divider-v2-light.svg" width="100%" alt="Divider"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/section-05-project-structure-und-tests-v2-dark.svg"><img src="assets/readme/section-05-project-structure-und-tests-v2-light.svg" width="100%" alt="05 · Project structure & tests"></picture>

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

**Tests**

```bash
.venv/bin/python test_v02_features.py
```

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/divider-v2-dark.svg"><img src="assets/readme/divider-v2-light.svg" width="100%" alt="Divider"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/section-06-troubleshooting-v2-dark.svg"><img src="assets/readme/section-06-troubleshooting-v2-light.svg" width="100%" alt="06 · Troubleshooting"></picture>

- **"Address already in use"** — something is already listening on port
  9042; stop it or start the server on another port
  (`python run_server.py --port 9999`).
- **GUI doesn't open** — check PySide6 is installed in the active
  environment (`pip install --upgrade PySide6`).
- **Connection refused** — make sure the server is running
  (`python run_server.py`) before starting the GUI with `--no-server`.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/footer-v2-dark.svg"><img src="assets/readme/footer-v2-light.svg" width="100%" alt="SZARKWEB · v0.2.0 · AN EXPERIMENT"></picture>
