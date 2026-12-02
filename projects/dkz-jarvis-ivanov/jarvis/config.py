"""DkZ JARVIS · config.py · lokale Konfiguration (~/.dkz-jarvis/config.json)"""
from __future__ import annotations
import json, os
from pathlib import Path

HOME = Path.home() / ".dkz-jarvis"
CFG = HOME / "config.json"
SNIPPETS = HOME / "snippets"

DEFAULTS = {
    "anthropic_api_key": "",
    "provider": "ollama",
    "model": "claude-sonnet-5",
    "ollama_model": "deepseek-coder-v2:16b",
    "voicebox_url": "http://127.0.0.1:17493",   # lokale Voicebox-API
    "voicebox_profile_id": None,            # optional: eigenes/Consent-Profil
    "voice_language": "de",
    "persona": "jarvis",
    "tts_backend": "auto",                  # auto | voicebox | browser
    "server_port": 8790,
}


def ensure_dirs() -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    for cat in ["Task", "Talk", "Meeting", "Notes", "UseCases", "Ideen"]:
        (SNIPPETS / cat).mkdir(parents=True, exist_ok=True)


def load() -> dict:
    ensure_dirs()
    cfg = dict(DEFAULTS)
    if CFG.exists():
        try:
            cfg.update(json.loads(CFG.read_text(encoding="utf-8")))
        except Exception:
            pass
    # ENV überschreibt Datei (praktisch fürs Testen)
    if os.environ.get("ANTHROPIC_API_KEY"):
        cfg["anthropic_api_key"] = os.environ["ANTHROPIC_API_KEY"]
    return cfg


def save(cfg: dict) -> None:
    ensure_dirs()
    CFG.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")


def have_key() -> bool:
    return bool(load().get("anthropic_api_key"))
