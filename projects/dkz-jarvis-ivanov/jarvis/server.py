"""DkZ JARVIS · server.py · FastAPI-Backend (Ivanov-Architektur, DkZ-fusioniert)."""
from __future__ import annotations
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from . import brain, voice, snippets, browser
from .config import load, save

WEB = Path(__file__).resolve().parent.parent / "web"
app = FastAPI(title="DkZ JARVIS (Ivanov-Fusion)", version="1.01.2_05")


@app.get("/", response_class=HTMLResponse)
def index():
    return (WEB / "index.html").read_text(encoding="utf-8")


@app.get("/api/config")
def get_config():
    c = load()
    c["anthropic_api_key"] = "***" if c["anthropic_api_key"] else ""  # nie ausliefern
    return c


@app.post("/api/config")
async def set_config(body: dict):
    c = load()
    for k in ("model", "ollama_model", "provider", "voice_language", "persona",
              "tts_backend", "voicebox_url", "voicebox_profile_id"):
        if k in body:
            c[k] = body[k]
    save(c)
    return {"ok": True}


@app.post("/api/chat")
async def chat(body: dict):
    """1) Snippet aus User-Text · 2) optional Web-Recherche · 3) Claude · 4) TTS."""
    messages = body.get("messages", [])
    user_text = messages[-1]["content"] if messages else ""

    snip = snippets.save_snippet(user_text, source="chat")

    system_extra = ""
    if body.get("research") and user_text:
        web = browser.search_web(user_text)
        if web.get("ok"):
            system_extra = f"Web-Recherche zu „{user_text}“:\n{web.get('text','')[:2500]}"

    answer = brain.ask(messages, system_extra=system_extra)
    tts = voice.synth(answer)
    return JSONResponse({"answer": answer, "snippet": snip, "tts": tts})


@app.post("/api/speak")
async def speak(body: dict):
    return voice.synth(body.get("text", ""))


@app.post("/api/snippet")
async def snippet(body: dict):
    return snippets.save_snippet(body.get("text", ""), source=body.get("source", "manual"),
                                 tags=body.get("tags"))


@app.get("/api/snippets")
def list_snippets():
    return snippets.recent()


@app.post("/api/browse")
async def do_browse(body: dict):
    return browser.browse(body.get("url", ""))
