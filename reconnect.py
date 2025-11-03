#!/usr/bin/env python3
import os, time, traceback
from playwright.sync_api import sync_playwright

# ANSI-Farben
RESET = "\033[0m"
BOLD = "\033[1m"
BLUE = "\033[94m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"

FB_USER = os.getenv("FB_USER")
FB_PASS = os.getenv("FB_PASS")
FB_URL = os.getenv("FB_URL", "http://fritz.box")

def log(msg, color=RESET):
    """Farbiges Logging mit Zeitstempel."""
    print(f"{BOLD}[{time.strftime('%Y-%m-%d %H:%M:%S')}] {color}{msg}{RESET}", flush=True)

def reconnect_fritzbox():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # zum Debuggen headless=False
        page = browser.new_page()
        try:
            log("Login an FRITZ!Box …", CYAN)
            page.goto(f"{FB_URL}/login.lua", timeout=30000)

            page.wait_for_selector('#uiViewUser')
            page.select_option('#uiViewUser', FB_USER)
            page.fill('input[name="uiPass"]', FB_PASS)
            page.click('#submitLoginBtn')
            page.wait_for_load_state('networkidle')
            time.sleep(5)

            # Nach Login auf neue SPA-GUI umschalten
            log("Öffne Online-Monitor / Verbindungsdetails …", CYAN)
            page.goto(f"{FB_URL}/#/online-monitor/details", timeout=30000)
            page.wait_for_load_state('networkidle')
            time.sleep(7)

            # Button finden: „Neu verbinden“ oder „Verbindung trennen“
            log("Suche Reconnect-Button …", CYAN)
            btn = page.locator("button:has-text('Neu verbinden')")
            if not btn.count():
                btn = page.locator("button:has-text('Verbindung trennen')")
            if btn.count():
                btn.first.click()
                log("Reconnect-Button wird geklickt.", GREEN)
            else:
                raise Exception("Reconnect-Button nicht gefunden!")

            time.sleep(5)  # kurz warten, bis Verbindung neu aufgebaut ist
            log("Reconnect erfolgreich abgeschlossen!", GREEN)

        except Exception:
            log("⚠️ Fehler im Reconnect-Prozess!", RED)
            log(traceback.format_exc(), RED)
            try:
                os.makedirs("/app/debug", exist_ok=True)
                page.screenshot(path="/app/debug/login-debug.png", full_page=True)
                with open("/app/debug/login-debug.html", "w", encoding="utf-8") as f:
                    f.write(page.content())
                log("Debug-Dateien erstellt!", YELLOW)
            except Exception as dbg:
                log("Fehler beim Debug-Export: " + str(dbg), RED)
        finally:
            browser.close()

if __name__ == "__main__":
    print(f"\n{BOLD}{BLUE}--- Starte Reconnect-Prozess ---{RESET}\n")
    reconnect_fritzbox()