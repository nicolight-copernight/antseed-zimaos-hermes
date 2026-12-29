<p align="center"><img src="icon.png" width="128" alt="AntSeed"></p>

🌐 **Español** · [English](README.en.md) · [简体中文](README.zh.md)

# AntSeed para ZimaOS + Hermes

![Interfaz web de AntSeed: modelos gratis, principal y respaldos](interfaz.png)

App de ZimaOS/CasaOS para correr el comprador de [AntSeed](https://antseed.com) en tu homelab y usarlo desde [Hermes Agent](https://hermes-agent.nousresearch.com), solo con modelos gratis.

## Qué hace

- Corre `antseed buyer start` con topes de precio en **0 USD**: solo modelos gratis, sin fondear billetera.
- Aparece como app en el panel de ZimaOS, con su icono, para reiniciarla o desinstalarla cuando quieras.
- Interfaz web en el puerto **8378**: lista en vivo solo los modelos de chat gratis (precio 0 USD, refresco cada 1 hora), te deja elegir el modelo principal y hasta 6 respaldos, y los aplica a la configuración de Hermes.
- Botón de prueba gratuita desde la interfaz.

La API de AntSeed queda en `127.0.0.1:8377`, solo local. Hermes debe correr en red host para alcanzarla.

## Instalación automatizada

Primero instalá **Hermes Agent** desde la tienda de ZimaOS y dejalo corriendo. Después, en la terminal de tu ZimaBoard (SSH o terminal web):

```sh
git clone https://github.com/nicolight-copernight/antseed-zimaos-hermes.git
cd antseed-zimaos-hermes
sh instalar.sh
```

El script crea `/DATA/AppData/antseed`, copia la interfaz e instala la app con `casaos-cli`. No toca ninguna otra app.

## Artículo y guía manual

- Artículo paso a paso para quien no sabe nada de servidores: [Modelos de inteligencia artificial gratis en tu casa, sin meter un dólar](https://nicolightcopernight.com/ia-gratis-en-tu-casa-antseed-zimaboard/).
- ¿Preferís hacer el proceso a mano, sin esta app? Seguí la guía manual anterior: [Modelos de IA «ilimitados» y gratis para tu agente Hermes, con AntSeed y un ZimaBoard](https://nicolightcopernight.com/hermes-antseed-18/).

## Usuario y contraseña de la interfaz

La interfaz web (puerto 8378) pide usuario y contraseña. Los valores por defecto están en el `docker-compose.yml`, en el servicio `antseed-ui`:

```yaml
    environment:
      ANTSEED_UI_USER: antseed
      ANTSEED_UI_PASS: cambiar-esta-clave
```

Cambialos por los tuyos antes de exponer la interfaz fuera de tu red local. En ZimaOS se editan en los ajustes de la aplicación AntSeed; en Docker puro, en el YAML, y luego se recrea el contenedor `antseed-ui`.

## Docker puro (sin ZimaOS)

También funciona con Docker y Docker Compose en cualquier Linux, porque la app son dos contenedores en red host. Solo hay que ajustar las rutas del `docker-compose.yml`:

1. Cloná el repo y creá la carpeta de datos: `mkdir -p data && cp ui.py data/`
2. En `docker-compose.yml`, cambiá `/DATA/AppData/antseed` por la ruta absoluta de tu carpeta `data`, y `/DATA/AppData/hermes/config.yaml` por la ruta del `config.yaml` de tu Hermes.
3. Levantalo: `docker compose up -d`
4. Interfaz en `http://localhost:8378/`, API de AntSeed en `127.0.0.1:8377`.

El bloque `x-casaos` del compose es solo para ZimaOS; Docker lo ignora. Hermes también debe correr en red host para alcanzar la API local.

## Hermes

1. Instalá Hermes Agent desde la tienda de ZimaOS.
2. Poné la app Hermes en **red host** (ajustes de la app), para que alcance `127.0.0.1:8377`.
3. En Hermes, proveedor `custom`, base URL `http://127.0.0.1:8377/v1`.
4. Abrí la app AntSeed (puerto 8378), elegí principal y respaldos gratis, y tocá **Aplicar a Hermes**.

## Archivos

- `docker-compose.yml` — la app de ZimaOS (comprador + interfaz).
- `ui.py` — interfaz web y aplicación de la selección a Hermes.
- `instalar.sh` — instalación automatizada.

## Versión de Hermes

Probado con **Hermes Agent v1.1.0 (2026.9.24)**, el paquete oficial de la tienda de ZimaOS. En esta versión, los respaldos pueden compartir el mismo proveedor `custom` y la misma dirección de AntSeed, cada uno con su modelo, sin necesidad de perfiles separados. En versiones viejas de Hermes eso podía fallar en el segundo o tercer respaldo y requerir perfiles; si te pasa, actualizá Hermes.

## Notas

- Algunos modelos «free» exigen staking de ANTS; la lista muestra precio 0, pero un proveedor puede rechazar sin staking. Probá con el botón antes de dejarlo como principal.
- Sin garantía. Revisá el compose antes de instalarlo, como con cualquier app de tu homelab.

Hecho con ❤️ por [Nicolight Copernight](https://nicolightcopernight.com).
San Salvador, El Salvador
