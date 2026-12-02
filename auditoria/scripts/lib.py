"""Utilidades Playwright para la auditoría (solo interacción visible, sin leer soluciones)."""
import json, os, re, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
URL = "file://" + os.path.join(ROOT, "racionalesMYP3.html")
SHOTS = os.path.join(ROOT, "auditoria", "capturas", "b2")
VIEWS = {"ipad": dict(viewport={"width": 820, "height": 1180}, device_scale_factor=2, has_touch=True),
         "movil": dict(viewport={"width": 390, "height": 844}, device_scale_factor=2, has_touch=True, is_mobile=True),
         "pc": dict(viewport={"width": 1280, "height": 800})}

class S:
    def __init__(self, view="ipad"):
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch()
        self.ctx = self.b.new_context(locale="es-ES", **VIEWS[view])
        self.pg = self.ctx.new_page()
        self.errors = []
        self.pg.on("pageerror", lambda e: self.errors.append(str(e)))
        self.pg.on("console", lambda m: self.errors.append("console:" + m.text) if m.type == "error" and "ERR_" not in m.text and "Failed to load" not in m.text else None)
        self.pg.goto(URL)
    def text(self, sel="body"):
        return re.sub(r"\n{2,}", "\n", self.pg.inner_text(sel)).strip()
    def btns(self):
        return [b.strip() for b in self.pg.locator("button:visible").all_inner_texts()]
    def click(self, name, exact=False, nth=0):
        self.pg.get_by_role("button", name=name, exact=exact).nth(nth).click()
        self.pg.wait_for_timeout(250)
    def shot(self, name, full=False):
        self.pg.screenshot(path=os.path.join(SHOTS, name + ".png"), full_page=full)
    def close(self):
        self.b.close(); self.p.stop()
