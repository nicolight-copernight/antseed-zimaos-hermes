#!/bin/sh
# Instala la app AntSeed en ZimaOS. Solo toca esta app.
set -e
cd "$(dirname "$0")"
mkdir -p /DATA/AppData/antseed
cp ui.py /DATA/AppData/antseed/ui.py
casaos-cli app-management install -f docker-compose.yml --dry-run
casaos-cli app-management install -f docker-compose.yml
echo "AntSeed instalado. Interfaz: http://$(hostname -I | awk '{print $1}'):8378/"
echo "Hermes debe estar en red host y apuntar a http://127.0.0.1:8377/v1"
