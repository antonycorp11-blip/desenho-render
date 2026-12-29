#!/bin/zsh
# espera a cota voltar (04:01 no relógio do Mac) e grava: narração toda na mesma voz/modelo
while [ $(date +%H%M) -lt 0401 ]; do sleep 30; done
cd "$(dirname "$0")/.."
python3 pov/grava.py f n1 n2 n3 n4 n5 n6 n7 n8; python3 pov/grava.py l l1 t1 t2 t3; ls -la pov/voz; date
