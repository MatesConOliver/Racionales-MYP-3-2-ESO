"""Reproduce tres observaciones F2 en la interfaz del HTML auditado.

Desde la raíz, con Playwright para Python y Chromium disponibles:
    python auditoria/scripts/f2_recorridos.py

CHROMIUM_PATH permite indicar otro ejecutable de Chromium.
Los valores corresponden a los primeros casos de la revisión indicada en F2.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import shutil
from threading import Thread

from playwright.sync_api import sync_playwright


class LocalHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass


def button(page, name, index=0):
    return page.get_by_role("button", name=name, exact=True).nth(index)


def objective(page, area, item):
    button(page, "⌂ Inicio").click()
    button(page, "Entrar", area - 1).click()
    button(page, "Abrir", item - 1).click()


def submit(page, value):
    page.get_by_role("textbox").last.fill(value)
    button(page, "Comprobar").click()


def equivalents(page):
    objective(page, 2, 1)
    for name in ("Investigar", "Se mantiene", "Comprobar mi predicción", "× 2",
                 "Continuar", "÷ 4", "Continuar",
                 "Tienen el mismo valor, aunque cambie la partición.", "Comprobar"):
        button(page, name).click()
    submit(page, "6")
    print(page.get_by_role("heading", name="Investigación completada").inner_text())
    button(page, "⌂ Inicio").click()
    button(page, "🏅 Mi progreso").click()
    print(page.get_by_role("heading", name="🌱 Estoy aprendiendo", exact=False).inner_text())


def density(page):
    objective(page, 3, 2)
    for name in ("Explorar", "Uno", "Continuar"):
        button(page, name).click()
    submit(page, "0,45")
    button(page, "10 partes").click()
    button(page, "Continuar").click()
    submit(page, "0,42")
    button(page, "Siempre puedo encontrar otro racional.").click()
    page.get_by_role("textbox", name="Tu número").fill("-0,25")
    check = button(page, "Comprobar")
    print("Comprobar habilitado con número válido y casilla vacía:", check.is_enabled())
    page.get_by_role("checkbox").check()
    print("Comprobar habilitado tras la autorrevisión:", check.is_enabled())
    check.click()
    print(page.get_by_role("heading", name="Investigación completada").inner_text())


def landmarks(page):
    for area in range(1, 7):
        button(page, "⌂ Inicio").click()
        button(page, "Entrar", area - 1).click()
        name = page.get_by_role("region").first.aria_snapshot().splitlines()[0]
        print(area, page.get_by_role("heading", level=2).inner_text(), name, sep=" | ")


def main():
    root = Path(__file__).resolve().parents[2]
    handler = partial(LocalHandler, directory=str(root))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(
                    executable_path=os.getenv("CHROMIUM_PATH") or shutil.which("chromium")
                )
                for run in (equivalents, density, landmarks):
                    context = browser.new_context(
                        viewport={"width": 820, "height": 1180}, is_mobile=True,
                        has_touch=True, locale="es-ES",
                        user_agent=playwright.devices["iPad (gen 7)"]["user_agent"],
                    )
                    page = context.new_page()
                    page.goto(f"http://127.0.0.1:{server.server_port}/racionalesMYP3.html")
                    button(page, "Continuar").click()
                    run(page)
                    context.close()
                browser.close()
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()
