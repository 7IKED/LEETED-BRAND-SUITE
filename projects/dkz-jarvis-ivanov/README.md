# DkZ JARVIS · Ivanov-Fusion · v1.01.2_05

Julian Ivanovs JARVIS-Architektur (Claude · FastAPI · Playwright · Web Speech API),
**fusioniert mit dem DkZ-Ökosystem**: ElevenLabs ist durch die lokale **Voicebox**
ersetzt, und die **Snippet-Pipeline** ist eingebaut — alles, was du sagst, wird
automatisch in Task / Talk / Meeting / Notes / UseCases / Ideen einsortiert.

## Was Jarvis kann (wie im Video)
- **Sprechen & Zuhören:** Mikrofon-Eingabe über die Web Speech API, Sprachausgabe über Voicebox (Fallback: Browser-Stimme).
- **Denken:** Anthropic Claude als Gehirn, mit Jarvis-Persona (deutsch, knapp, vorausschauend).
- **Browser steuern & recherchieren:** Playwright öffnet Seiten, liest den Bildschirm aus (Text + Screenshot), Web-Recherche per Checkbox.
- **Snippets:** Jede Äußerung wird kategorisiert und als Markdown in `~/.dkz-jarvis/snippets/<Kategorie>/` gespeichert. Live-Board rechts.

## Start — zwei Wege

### A) Sofort starten (empfohlen, kein Bau nötig)
Doppelklick auf **`START_JARVIS.bat`**. Beim ersten Mal richtet es alles ein und
**fragt direkt nach deinem Anthropic-API-Key**. Danach öffnet sich Jarvis im Browser.

### B) Echte EXE bauen
Doppelklick auf **`build_exe.bat`** → erzeugt **`dist\JARVIS.exe`**.
Diese EXE doppelklicken → **Key-Dialog** erscheint → Jarvis startet.

> Voraussetzung für beide: **Python 3.11+** installiert (python.org, beim Setup „Add to PATH" anhaken).
> Der API-Key kommt von https://console.anthropic.com → API Keys (beginnt mit `sk-ant-`).

## Voicebox anbinden (optional, für eigene/Jarvis-Stimme)
Läuft Voicebox lokal (Standard `http://127.0.0.1:17493`), nutzt Jarvis sie automatisch.
In den Einstellungen (rechts unten) lässt sich URL, Modell und TTS-Backend umstellen.
Ohne Voicebox spricht Jarvis über die eingebaute Browser-Stimme — funktioniert sofort.

## Autostart beim Hochfahren (wie im Video)
`START_JARVIS.bat` in den Autostart-Ordner legen:
Windows-Taste + R → `shell:startup` → Verknüpfung zu `START_JARVIS.bat` hineinlegen.

## Architektur
```
Mikrofon ─(Web Speech API)→ Browser-UI ──HTTP──> FastAPI (server.py)
                                                    ├─ snippets.py  → Markdown-Snippets (6 Kategorien)
                                                    ├─ browser.py   → Playwright (steuern/auslesen/recherchieren)
                                                    ├─ brain.py     → Claude (Anthropic API)
                                                    └─ voice.py     → Voicebox-TTS (Fallback: Browser)
Antwort + Audio ─────────────────────────────────> Browser-UI (Sprachausgabe + Snippet-Board)
```

## Dateien
- `launcher.py` — Key-Prompt + Serverstart + Browseröffnung
- `jarvis/` — server, brain, voice, browser, snippets, config
- `web/index.html` — Oberfläche (Matrix/DkZ-Stil)
- `START_JARVIS.bat` · `build_exe.bat` · `jarvis.spec` · `requirements.txt`
