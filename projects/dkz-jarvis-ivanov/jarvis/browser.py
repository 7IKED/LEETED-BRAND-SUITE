"""DkZ JARVIS · browser.py · Browser steuern + Bildschirm auslesen (Playwright).

Entspricht Ivanovs Funktionen: Browser steuern, im Web recherchieren, Seite
auslesen. Synchron gehalten, damit es einfach aus FastAPI-Threads läuft.
"""
from __future__ import annotations


def browse(url: str, extract: bool = True) -> dict:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return {"ok": False, "error": "Playwright fehlt. 'pip install playwright' + 'playwright install chromium'."}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            title = page.title()
            text = ""
            if extract:
                text = page.inner_text("body")[:6000]
            shot = page.screenshot()  # bytes, PNG
            browser.close()
            import base64
            return {"ok": True, "title": title, "text": text,
                    "screenshot_base64": base64.b64encode(shot).decode()}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def search_web(query: str) -> dict:
    """Einfache Recherche über DuckDuckGo-HTML (keine API-Keys nötig)."""
    from urllib.parse import quote
    res = browse(f"https://duckduckgo.com/html/?q={quote(query)}", extract=True)
    if res.get("ok"):
        res["query"] = query
    return res
