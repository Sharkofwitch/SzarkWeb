# Quick Start Guide

## Starten der Anwendung

Die einfachste Methode, SzarkWeb zu starten:

```bash
# 1. Aktiviere die virtuelle Umgebung (falls noch nicht aktiviert)
source .venv/bin/activate

# 2. Starte die Anwendung (Server + GUI)
python run_szarkweb.py
```

## Alternativ: Server separat starten

Falls Sie Server und Client getrennt starten möchten:

**Terminal 1 (Server):**
```bash
source .venv/bin/activate
python run_server.py
```

**Terminal 2 (GUI Client):**
```bash
source .venv/bin/activate
python run_szarkweb.py --no-server
```

## Erste Schritte in der GUI

1. Die Welcome-Seite lädt automatisch beim Start
2. Geben Sie eine SZP-URL in die Adressleiste ein
3. Drücken Sie Enter oder klicken Sie "Go"

### Beispiel-URLs zum Ausprobieren:

- `szp://localhost:9042/` – Startseite
- `szp://localhost:9042/welcome` – Willkommensseite
- `szp://localhost:9042/time` – Aktuelle Serverzeit
- `szp://localhost:9042/echo` – Echo-Test

## Hinweis zu Port 9042

Falls Port 9042 auf Ihrem System blockiert ist, können Sie einen alternativen Port verwenden:

```bash
# Server auf Port 9999 starten
python run_server.py --port 9999
```

Dann im Browser verwenden Sie:
```
szp://localhost:9999/welcome
```

## Tests ausführen

```bash
# Standard-Tests (Port 9999)
python test_client_alt.py
```

## Troubleshooting

**Problem:** "Address already in use"
```bash
# Port 9042 freigeben
lsof -i :9042 | grep LISTEN | awk '{print $2}' | xargs kill -9
```

**Problem:** GUI öffnet sich nicht
```bash
# PySide6 neu installieren
pip install --upgrade PySide6
```

---

Viel Erfolg mit SzarkWeb! 🚀
