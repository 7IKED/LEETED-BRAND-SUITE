"""DkZ JARVIS · launcher.py · Startpunkt der EXE.

Beim ersten Start (oder wenn kein Key hinterlegt ist) fragt ein Dialog direkt
nach dem Anthropic-API-Key, speichert ihn lokal, startet dann den FastAPI-
Server und öffnet die Jarvis-Weboberfläche im Standardbrowser.
"""
from __future__ import annotations
import sys, threading, time, webbrowser

from jarvis.config import load, save, have_key


def ask_api_key() -> str:
    """Grafischer Dialog (Tkinter), Konsole als Fallback."""
    prompt = "Anthropic API-Key eingeben (beginnt mit 'sk-ant-'):"
    try:
        import tkinter as tk
        from tkinter import simpledialog, messagebox
        root = tk.Tk()
        root.withdraw()
        root.title("DkZ JARVIS")
        key = simpledialog.askstring("DkZ JARVIS · Setup", prompt, show="*")
        if key:
            messagebox.showinfo("DkZ JARVIS", "Key gespeichert. Jarvis startet …")
        root.destroy()
        return (key or "").strip()
    except Exception:
        try:
            return input(prompt + " ").strip()
        except EOFError:
            return ""


def ensure_key() -> None:
    if have_key():
        return
    key = ask_api_key()
    if not key:
        print("Kein Key eingegeben – Abbruch.")
        sys.exit(1)
    cfg = load()
    cfg["anthropic_api_key"] = key
    save(cfg)


def ensure_ollama() -> None:
    cfg = load()
    if cfg.get("provider") != "ollama" or not cfg.get("ollama_auto_start"):
        return
    try:
        import psutil
        for p in psutil.process_iter(["name"]):
            if p.info["name"] and "ollama" in p.info["name"].lower():
                return
    except ImportError:
        pass
    import subprocess
    subprocess.Popen(["ollama", "serve"], creationflags=subprocess.CREATE_NO_WINDOW)
    import time; time.sleep(3)


def run_server() -> None:
    import uvicorn
    from jarvis.server import app
    cfg = load()
    uvicorn.run(app, host="127.0.0.1", port=cfg.get("server_port", 8790), log_level="warning")


def main() -> None:
    try:
        print("╔══════════════════════════════════════╗")
        print("║  DkZ JARVIS · Ivanov-Fusion · v1.01.2_05  ║")
        print("╚══════════════════════════════════════╝")
    except UnicodeEncodeError:
        print("=== DkZ JARVIS · Ivanov-Fusion · v1.01.2_05 ===")
    ensure_key()
    ensure_ollama()
    cfg = load()
    port = cfg.get("server_port", 8790)
    threading.Thread(target=run_server, daemon=True).start()
    time.sleep(1.5)
    url = f"http://127.0.0.1:{port}/"
    try:
        print(f"→ Jarvis läuft: {url}")
    except UnicodeEncodeError:
        print(f">> Jarvis laeuft: {url}")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        print("\nJarvis beendet.")


if __name__ == "__main__":
    main()
