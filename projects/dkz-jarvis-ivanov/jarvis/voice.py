"""DkZ JARVIS · voice.py · Voicebox-TTS statt ElevenLabs (mit Browser-Fallback).

Ivanovs Jarvis nutzt ElevenLabs. Hier ersetzt durch die lokale Voicebox-API
(deine bestehende DkZ-Komponente). Ist Voicebox nicht erreichbar, meldet der
Backend das und die Web-UI spricht über die Web-Speech-Synthesis des Browsers.
"""
from __future__ import annotations
import base64
from .config import load


def synth(text: str) -> dict:
    """Gibt Audio (base64) von Voicebox zurück – oder Signal für Browser-TTS."""
    cfg = load()
    backend = cfg.get("tts_backend", "auto")
    if backend == "browser":
        return {"mode": "browser", "text": text}
    try:
        import httpx
        payload = {"text": text, "language": cfg.get("voice_language", "de")}
        if cfg.get("voicebox_profile_id"):
            payload["profile_id"] = cfg["voicebox_profile_id"]
        r = httpx.post(f"{cfg['voicebox_url']}/generate", json=payload, timeout=60)
        r.raise_for_status()
        data = r.json()
        # Voicebox liefert je nach Version audio-URL oder base64; beides abfangen
        if "audio_base64" in data:
            return {"mode": "voicebox", "audio_base64": data["audio_base64"], "mime": data.get("mime", "audio/wav")}
        if "audio_url" in data:
            return {"mode": "voicebox_url", "audio_url": data["audio_url"]}
        # Fallback: rohe Bytes
        if r.headers.get("content-type", "").startswith("audio"):
            return {"mode": "voicebox", "audio_base64": base64.b64encode(r.content).decode(), "mime": r.headers["content-type"]}
    except Exception as e:
        return {"mode": "browser", "text": text, "note": f"Voicebox nicht erreichbar ({e}) – Browser-TTS"}
    return {"mode": "browser", "text": text, "note": "Unerwartete Voicebox-Antwort – Browser-TTS"}
