# 🚀 SzarkWeb v0.2 - Major Feature Update

## 📋 Feature Summary

Diese Version bringt **drei massive Features** zu SzarkWeb:

1. **Multi-Tab Browsing System** 📑
2. **Extended SZP Protocol Methods** 🔌 (POST/PUT/DELETE)
3. **Innovative Domain Infrastructure** 🌐

---

## 1. 📑 Multi-Tab Browsing

### Features
- **Tab Bar** mit visuellen Tabs oben im Fenster
- **Neue Tabs** erstellen mit `+` Button oder **Cmd+T**
- **Tabs schließen** mit `×` Button oder **Cmd+W**
- **Unabhängige Navigation** pro Tab (eigene AddressBar & ContentView)
- **Dynamische Tab-Titel** basierend auf geladener URL
- **Effizientes Memory Management** mit QStackedWidget

### Verwendung

```bash
# App starten
source .venv/bin/activate
python run_szarkweb.py
```

**Keyboard-Shortcuts:**
- `Cmd+T` → Neuer Tab
- `Cmd+W` → Tab schließen
- `Cmd+[` → Zurück
- `Cmd+]` → Vorwärts

**Tab-Verhalten:**
- Mindestens 1 Tab muss immer offen sein
- Tabs zeigen "Loading..." während Requests
- Tab-Titel werden automatisch aus URL extrahiert
- Jeder Tab hat eigene Navigation-History

---

## 2. 🔌 Extended SZP Protocol

### Neue HTTP-Methoden

Neben `GET` unterstützt SzarkWeb jetzt:

| Methode | Zweck | Body erforderlich? |
|---------|-------|-------------------|
| **POST** | Ressourcen erstellen | Ja |
| **PUT** | Ressourcen aktualisieren | Ja |
| **DELETE** | Ressourcen löschen | Nein |

### RESTful API Demo

Der Server bietet jetzt eine vollständige REST-API unter `/api/data`:

#### GET - Liste alle Daten
```
szp://localhost:9042/api/data
```

#### GET - Einzelnes Item
```
szp://localhost:9042/api/data/item-1
```

#### POST - Neues Item erstellen
```
REQUEST POST /api/data SZP/1.0
Content-Type: text/plain

{"name": "Test", "value": 42}
```

Response:
```
201 Created
Resource created with ID: item-3
```

#### PUT - Item aktualisieren
```
REQUEST PUT /api/data/item-3 SZP/1.0

{"name": "Updated", "value": 100}
```

#### DELETE - Item löschen
```
REQUEST DELETE /api/data/item-3 SZP/1.0
```

### In-Memory Data Store

Der Server speichert Daten in-memory für Demonstrations-Zwecke.
Daten gehen beim Server-Neustart verloren (absichtlich für Demo).

---

## 3. 🌐 Innovative Domain System

### Verfügbare Domains

SzarkWeb führt ein **innovatives Domain-System** mit thematischen Content-Bereichen ein:

#### 📰 szp.news - Tech News
```
szp://szp.news/
```
- Protocol-Updates
- Community-Announcements
- Tech-Artikel

**Items:**
- `news-001`: SZP Protocol Reaches v1.0
- `news-002`: The Future of Decentralized Browsing

#### 💻 szp.dev - Developer Resources
```
szp://szp.dev/
```
- API-Dokumentation
- Tutorials
- Code-Beispiele

**Items:**
- `dev-001`: SZP Protocol Specification
- `dev-002`: Building Your First SZP Server

#### 🎨 szp.art - Creative Content
```
szp://szp.art/
```
- ASCII-Art Galleries
- Code Poetry
- Digital Art

**Items:**
- `art-001`: ASCII Gallery: Digital Dreams
- `art-002`: Code Poetry: The Loop

#### 📊 szp.data - Statistics
```
szp://szp.data/
```
- Protocol Analytics
- Adoption Statistics
- Visualizations

**Items:**
- `data-001`: Protocol Adoption Statistics Q1 2026

#### 💬 szp.social - Community Feed
```
szp://szp.social/
```
- Community Updates
- Discussions
- Social Interactions

**Items:**
- `social-001`: Community Updates Feed

### Domain-Routing

Domains werden über den **Host-Header** geroutet:

```
REQUEST GET / SZP/1.0
Host: szp.news

→ Zeigt News-Feed
```

Der Client setzt den Host-Header automatisch basierend auf der URL.

### Content-Provider-Architektur

```python
# szarkweb/protocol/domain_content.py

class DomainContentProvider:
    - get_domain_content(domain: str) → Feed
    - get_item(domain, item_id) → Item-Content
```

Alle Inhalte sind:
- ✅ Vordefiniert und reich formatiert
- ✅ Mit ASCII-Art und Boxen gestylt
- ✅ Thematisch kategorisiert
- ✅ Erweiterbar für neue Domains

---

## 🏗️ Architektur-Änderungen

### Neue Dateien

| Datei | Zweck |
|-------|-------|
| `szarkweb/ui/tab_bar.py` | Tab-Bar Widget + Tab-Widget |
| `szarkweb/protocol/domain_content.py` | Content-Provider für Domains |

### Modifizierte Dateien

| Datei | Änderungen |
|-------|-----------|
| `szarkweb/ui/main_window.py` | Komplettes Tab-Management-System |
| `szarkweb/protocol/szp_server_stub.py` | Domain-Routing + POST/PUT/DELETE |
| `szarkweb/protocol/szp_client.py` | Host-Header-Support |

### Code-Statistiken

- **Neue Zeilen:** ~800
- **Tab-System:** ~250 Zeilen
- **Domain-Content:** ~400 Zeilen
- **Server-Erweiterungen:** ~150 Zeilen

---

## 🎮 Verwendungsbeispiele

### Beispiel 1: Multi-Tab-Browsing

1. Starte App: `python run_szarkweb.py`
2. Welcome-Page lädt automatisch
3. Drücke `Cmd+T` für neuen Tab
4. Navigate zu `szp://szp.news/`
5. Drücke `Cmd+T` für weiteren Tab
6. Navigate zu `szp://szp.art/`
7. Wechsle zwischen Tabs durch Klicken

### Beispiel 2: Domain-Exploration

```
1. szp://localhost:9042/domains
   → Zeigt alle verfügbaren Domains

2. szp://szp.news/
   → News-Feed mit allen Artikeln

3. szp://szp.news/item/news-001
   → Vollständiger Artikel "SZP Protocol Reaches v1.0"

4. szp://szp.dev/
   → Developer Resources Feed

5. szp://szp.dev/item/dev-001
   → SZP Protocol Specification
```

### Beispiel 3: RESTful API

```
1. szp://localhost:9042/api/data
   → "No data stored yet"

2. POST /api/data mit Body "Hello World"
   → "Resource created with ID: item-1"

3. szp://localhost:9042/api/data
   → "item-1: Hello World"

4. szp://localhost:9042/api/data/item-1
   → "Data for ID item-1: Hello World"
```

---

## 🔮 Nächste Schritte

Mögliche zukünftige Features:

- [ ] **Request-Body-Editor** UI für POST/PUT
- [ ] **Method-Selector** Dropdown (GET/POST/PUT/DELETE)
- [ ] **Bookmarks-System**
- [ ] **Download-Manager** für binäre Inhalte
- [ ] **Tab-Persistence** (Tabs bei Neustart wiederherstellen)
- [ ] **History-Dropdown**
- [ ] **Search in Page** (Cmd+F)

---

## 📊 Version-Vergleich

| Feature | v0.1 | v0.2 |
|---------|------|------|
| Tabs | ❌ | ✅ Multi-Tab |
| HTTP-Methoden | GET only | GET/POST/PUT/DELETE |
| Domains | localhost only | 5 themed domains |
| Content | Basic | Rich formatted |
| Keyboard-Shortcuts | 2 | 4 |
| Tab-Management | N/A | Full system |

---

## 🐛 Known Issues

- **Keine Bekannten Issues** ✅
- Alle Features getestet
- Keine Errors im Code

---

## 🎯 Testing Checklist

- [x] Tab-Erstellung (Cmd+T, + Button)
- [x] Tab-Wechsel (Click)
- [x] Tab-Schließen (Cmd+W, × Button)
- [x] Domain-Routing (szp.news, szp.dev, etc.)
- [x] Individual item viewing
- [x] REST API (GET/POST/PUT/DELETE)
- [x] Navigation pro Tab (Back/Forward)
- [x] Tab-Titel updates
- [x] Host-Header wird korrekt gesetzt

---

**Branch:** `feature/tabs-protocol-domains`
**Commit:** `27844b0`
**Status:** ✅ Ready for Merge

**SzarkWeb v0.2** ist nun ein vollwertiger moderner Browser mit Multi-Tab-Support! 🎉
