#!/bin/zsh
# espera a cota de voz voltar (04:00 no Mac) e grava a história original
cd "$(dirname "$0")/.."
alvo=$(date -j -f "%Y-%m-%d %H:%M:%S" "2026-12-30 04:01:30" +%s)
while [ $(date +%s) -lt $alvo ]; do sleep 60; done
python3 alvorada/grava.py f n1 n2 n3 n4
python3 alvorada/grava.py l p1 p2
echo VOZES FIM
