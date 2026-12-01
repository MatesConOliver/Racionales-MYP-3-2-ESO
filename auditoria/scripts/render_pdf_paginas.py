"""Renderiza las páginas de un PDF escaneado a PNG (requiere pymupdf en .venv). Uso: render_pdf_paginas.py <fragmento_nombre> [dpi]"""
import sys, glob, pymupdf
f=[x for x in glob.glob("referencias/*.pdf") if sys.argv[1] in x][0]
dpi=int(sys.argv[2]) if len(sys.argv)>2 else 70
for i,p in enumerate(pymupdf.open(f)): p.get_pixmap(dpi=dpi).save(f"/tmp/pdf_{i}.png")
