#!/usr/bin/env bash
# Ejecutar en un clon de trabajo. Algunas suites regeneran capturas.
set -u
cd "$(dirname "$0")/../.." || exit 1
fase=${1:-todo}
case "$fase" in todo|logica|chromium|webkit) ;; *) echo "Usa todo, logica, chromium o webkit" >&2; exit 2;; esac
logs=${F1C_LOGS:-$(mktemp -d)}
mkdir -p "$logs" || exit 1
echo "Registros en $logs"
errores=0
run() {
  local nombre=$1
  shift
  if "$@" >"$logs/$nombre.log" 2>&1; then
    echo "PASS $nombre"
  else
    echo "FAIL $nombre ($logs/$nombre.log)" >&2
    errores=1
  fi
}
if [[ "$fase" == todo || "$fase" == logica ]]; then
  run logica node --test --test-concurrency=1 auditoria/scripts/{i*,f1a,f1b,f2a}_logica.js
fi
if [[ "$fase" == todo || "$fase" == chromium ]]; then
  for archivo in auditoria/scripts/{i*,f1a,f1b}_navegador.py; do
    run "$(basename "$archivo" .py)" python -u "$archivo"
  done
  run f2a_navegador python -u auditoria/scripts/f2a_navegador.py
  run f1_integrada python auditoria/scripts/f1c_historica.py
  run f1_referencia python auditoria/scripts/f1c_historica.py --referencia
  for origen in http file; do
    run "chromium_$origen" python auditoria/scripts/f1c_compatibilidad.py chromium --origen "$origen"
  done
fi
if [[ "$fase" == todo || "$fase" == webkit ]]; then
  for origen in http file; do
    run "webkit_$origen" python auditoria/scripts/f1c_compatibilidad.py webkit --origen "$origen"
  done
  run webkit_interfaz python auditoria/scripts/f1c_compatibilidad.py webkit --solo-interfaz
  run webkit_f2a python -u auditoria/scripts/f2a_navegador.py --motor webkit
fi
exit "$errores"
