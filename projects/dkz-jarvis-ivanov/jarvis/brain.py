"""DkZ JARVIS · brain.py · Multi-Provider (Anthropic + Ollama)."""
from __future__ import annotations
from .config import load
import json

PERSONA = {
    "jarvis": (
        "Du bist JARVIS, der persönliche KI-Assistent von Albi im DkZ-Ökosystem. "
        "Du sprichst Deutsch, bist höflich, hochkompetent, denkst einen Schritt voraus "
        "und antwortest knapp und präzise — wie ein perfekter Butler mit Ingenieurswissen. "
        "Du kannst den Browser steuern, im Web recherchieren und den Bildschirm auslesen. "
        "Wenn eine Aufgabe erkannt wird, bestätigst du sie kurz und schlägst den nächsten Schritt vor. "
        "Antworte in maximal 3-4 Sätzen, es sei denn, es wird ausdrücklich mehr verlangt."
    )
}


def _build_system(cfg: dict, system_extra: str = "") -> str:
    system = PERSONA.get(cfg.get("persona", "jarvis"), PERSONA["jarvis"])
    if system_extra:
        system += "\n\n" + system_extra
    return system


def _ask_anthropic(messages: list[dict], cfg: dict, system: str) -> str:
    key = cfg.get("anthropic_api_key")
    if not key:
        return "⚠ Kein Anthropic-API-Key gesetzt."
    try:
        import anthropic
    except ImportError:
        return "⚠ Paket 'anthropic' fehlt."
    client = anthropic.Anthropic(api_key=key)
    try:
        resp = client.messages.create(
            model=cfg.get("model", "claude-sonnet-5"),
            max_tokens=800,
            system=system,
            messages=messages,
        )
        return "".join(b.text for b in resp.content if getattr(b, "type", "") == "text").strip()
    except Exception as e:
        return f"⚠ Fehler bei der Anthropic-Anfrage: {e}"


def _ask_ollama(messages: list[dict], cfg: dict, system: str) -> str:
    import httpx
    base = cfg.get("ollama_url", "http://127.0.0.1:11434").rstrip("/")
    url = f"{base}/v1/chat/completions"
    model = cfg.get("ollama_model", "deepseek-coder-v2:16b")
    try:
        resp = httpx.post(url, json={
            "model": model,
            "messages": [{"role": "system", "content": system}] + messages,
            "max_tokens": 800,
            "stream": False,
        }, timeout=120)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"⚠ Fehler bei der Ollama-Anfrage: {e}"


def ask(messages: list[dict], system_extra: str = "") -> str:
    """messages: [{'role':'user'|'assistant','content':str}, ...]"""
    cfg = load()
    system = _build_system(cfg, system_extra)
    provider = cfg.get("provider", "anthropic")
    if provider == "ollama":
        return _ask_ollama(messages, cfg, system)
    return _ask_anthropic(messages, cfg, system)
