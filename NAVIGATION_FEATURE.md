# 🧭 Navigation Feature - Back/Forward

## Feature-Übersicht

Dieses Feature fügt vollständige Browser-ähnliche Navigation zu SzarkWeb hinzu:

- ✅ **Back/Forward-Buttons** in der AddressBar
- ✅ **Keyboard-Shortcuts** (Cmd+[ / Cmd+])
- ✅ **Automatisches Enable/Disable** der Buttons
- ✅ **Smart History Management** (keine Duplikate bei Back/Forward)

## Implementierte Komponenten

### 1. AppState (models.py)
```python
navigation_history: List[str]  # Liste aller besuchten URLs
navigation_index: int          # Aktueller Index in der History
```

**Methoden:**
- `can_navigate_back()` - Prüft ob Back möglich ist
- `can_navigate_forward()` - Prüft ob Forward möglich ist
- `add_navigation_entry(url)` - Fügt URL zur History hinzu

### 2. AppController (controller.py)
```python
navigate_back() -> Optional[str]     # Navigiert zurück
navigate_forward() -> Optional[str]  # Navigiert vorwärts
```

### 3. AddressBar Widget (widgets.py)
- **Neue UI-Elemente:**
  - `◀` Back-Button (links von URL-Feld)
  - `▶` Forward-Button (zwischen Back und URL)
  
- **Neue Signals:**
  - `back_requested`
  - `forward_requested`

- **Methode:**
  - `update_navigation_buttons(can_back, can_forward)` - Updated Button-States

### 4. MainWindow (main_window.py)
- **Keyboard-Shortcuts:**
  - `Cmd+[` → Back
  - `Cmd+]` → Forward

- **Event-Handler:**
  - `_on_back_requested()` - Back-Button/Shortcut
  - `_on_forward_requested()` - Forward-Button/Shortcut

## Verwendung

### Starten der App
```bash
source .venv/bin/activate
python run_szarkweb.py
```

### Navigation testen

1. **Normale Navigation:**
   - Öffne `szp://localhost:9042/welcome`
   - Navigiere zu `szp://localhost:9042/time`
   - Navigiere zu `szp://localhost:9042/echo`

2. **Back-Navigation:**
   - Klicke den **◀** Button oder drücke **Cmd+[**
   - Du solltest zurück zu `/time` kommen
   - Back-Button ist jetzt enabled, Forward-Button auch

3. **Forward-Navigation:**
   - Klicke den **▶** Button oder drücke **Cmd+]**
   - Du kommst wieder zu `/echo`
   - Forward-Button wird disabled (am Ende der History)

4. **History-Branching:**
   - Gehe zurück zu `/time`
   - Navigiere zu neuem Ziel: `szp://localhost:9042/`
   - → Forward-History wird gelöscht (wie im echten Browser)

## Technische Details

### Navigation-State-Machine

```
[welcome] ← → [time] ← → [echo]
   ↑                        ↑
   |                        |
index=0                  index=2

can_back()    = index > 0
can_forward() = index < len(history) - 1
```

### Smart History Management

Wenn du in der Mitte der History bist und zu einem neuen Ziel navigierst:
```python
# Vorher: [A, B, C, D] mit index=1 (bei B)
# Navigiere zu E:
# Nachher: [A, B, E] mit index=2 (bei E)
# → C und D werden aus Forward-History entfernt
```

## Code-Änderungen

| Datei | Zeilen geändert | Beschreibung |
|-------|----------------|--------------|
| `models.py` | +22 | Navigation-State & Methoden |
| `controller.py` | +37 | Back/Forward-Logik |
| `widgets.py` | +43 | UI-Buttons & Signals |
| `main_window.py` | +54 | Shortcuts & Event-Handler |
| **Total** | **+155** | - |

## Nächste mögliche Erweiterungen

- [ ] **History-Dropdown** mit allen besuchten URLs
- [ ] **Refresh-Button** (Cmd+R)
- [ ] **Home-Button** (zurück zur Start-URL)
- [ ] **Clear History** Funktion
- [ ] **Persistente History** (beim Neustart wiederherstellen)

## Testing Checklist

- [x] Back-Button funktioniert
- [x] Forward-Button funktioniert
- [x] Keyboard-Shortcuts Cmd+[ und Cmd+]
- [x] Buttons werden korrekt enabled/disabled
- [x] History-Branching (neue Navigation löscht Forward-History)
- [x] URL in AddressBar updated sich bei Back/Forward
- [x] Keine Duplikate in History bei Back/Forward

---

**Branch:** `feature/navigation-back-forward`  
**Commit:** `98675b1` - feat: Add Back/Forward navigation with keyboard shortcuts  
**Status:** ✅ Ready for Testing
