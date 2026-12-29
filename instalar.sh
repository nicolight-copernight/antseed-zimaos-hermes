#!/bin/sh
# Instala la app AntSeed en ZimaOS. Solo toca esta app.
set -e
cd "$(dirname "$0")"

if ! command -v casaos-cli >/dev/null 2>&1; then
  echo "No se encontro casaos-cli. Este instalador es para ZimaOS/CasaOS."
  exit 1
fi

if ! docker ps --format '{{.Names}}' | grep -qx hermes; then
  echo "Primero instala Hermes Agent desde la tienda de ZimaOS y dejalo corriendo."
  echo "La interfaz de AntSeed aplica la seleccion de modelos a su configuracion."
  exit 1
fi

mkdir -p /DATA/AppData/antseed
cp ui.py /DATA/AppData/antseed/ui.py
casaos-cli app-management install -f docker-compose.yml --dry-run
casaos-cli app-management install -f docker-compose.yml
echo "AntSeed instalado. Interfaz: http://$(hostname -i | awk '{print $1}'):8378/"
echo "Hermes debe estar en red host y apuntar a http://127.0.0.1:8377/v1"
echo "La primera lista de modelos gratis tarda unos minutos en aparecer."
