#!/bin/sh
# Commun aux trois outils de CI : démarre l'API, joue les cas, passe la porte.
# Sous Windows, "python3" peut être un faux raccourci : on l'essaie avant de le choisir.
if python3 -c "" 2>/dev/null; then PY=python3; else PY=python; fi
"$PY" api/serveur.py &
API=$!
trap 'kill $API 2>/dev/null' EXIT
# Attend que l'API réponde, 10 secondes au plus.
n=0
until "$PY" outils/appel.py GET /sante >/dev/null 2>&1; do
  n=$((n + 1))
  if [ "$n" -ge 10 ]; then echo "L'API ne démarre pas"; exit 2; fi
  sleep 1
done
# Un cas en échec ne coupe pas le script : c'est la porte qui décide.
"$PY" outils/jouer_cas.py cas/cas-de-test.csv || true
"$PY" outils/porte.py
