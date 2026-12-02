"""Cierre B2 (D2): texto completo de error y pistas en inglés para Divisores y Patrón de parejas."""
from b2_common import *
import re
s = home(); s.click("English")
for obj, ti in [(2, 0), (3, 1), (0, 2)]:
    s.pg.get_by_role("button", name="Enter").nth(0).click(); s.pg.get_by_role("button", name="Open").nth(obj).click()
    s.pg.get_by_role("button", name="Practise", exact=True).nth(ti).click(); s.pg.wait_for_timeout(300)
    if s.pg.locator("input[type=radio]").count(): s.pg.locator("label:has(input[type=radio])").nth(1).click()
    else: s.pg.locator("input:visible").first.fill("1 2 5" if obj == 2 else "7")
    s.click("Check"); 
    for _ in range(2):
        if s.pg.get_by_role("button", name="I need a hint").count(): s.click("I need a hint")
    t = s.text(); i = t.find("Check"); print(f"--- O{obj+1}T{ti+1}:", t[t.find("⚙️ Settings") + 11:].split("Learn at your pace")[0].replace("\n", " | ")[-650:])
    s.click("Home")
s.close()
