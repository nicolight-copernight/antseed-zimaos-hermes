<p align="center"><img src="icon.png" width="128" alt="AntSeed"></p>

🌐 [Español](README.md) · **English** · [简体中文](README.zh.md)

# AntSeed for ZimaOS + Hermes

![AntSeed web interface: free models, primary and fallbacks](interfaz.png)

A ZimaOS/CasaOS app to run the [AntSeed](https://antseed.com) buyer in your homelab and use it from [Hermes Agent](https://hermes-agent.nousresearch.com), with free models only.

## What it does

- Runs `antseed buyer start` with price caps at **0 USD**: free models only, no wallet funding.
- Shows up as an app in the ZimaOS panel, with its icon, so you can restart or uninstall it whenever you want.
- Web interface on port **8378**: lists live only the free chat models (0 USD price, refreshed every 1 hour), lets you pick the primary model and up to 6 fallbacks, and applies them to the Hermes configuration.
- Free test button from the interface.
- Interface in Spanish, English and Simplified Chinese (🌐 selector at the top).
- Optional Gotify/ntfy notifications if a selected model stops being offered for free.

The AntSeed API stays at `127.0.0.1:8377`, local only. Hermes must run on host network to reach it.

## Automated installation

First install **Hermes Agent** from the ZimaOS store and leave it running. Then, in your ZimaBoard terminal (SSH or web terminal):

```sh
git clone https://github.com/nicolight-copernight/antseed-zimaos-hermes.git
cd antseed-zimaos-hermes
sh instalar.sh
```

The script creates `/DATA/AppData/antseed`, copies the interface and installs the app with `casaos-cli`. It does not touch any other app.

## Article and manual guide

- Step-by-step article for people who know nothing about servers (Spanish): [Modelos de inteligencia artificial gratis en tu casa, sin meter un dólar](https://nicolightcopernight.com/ia-gratis-en-tu-casa-antseed-zimaboard/).
- Prefer to do it by hand, without this app? Follow the earlier manual guide (Spanish): [Modelos de IA «ilimitados» y gratis para tu agente Hermes, con AntSeed y un ZimaBoard](https://nicolightcopernight.com/hermes-antseed-18/).

## Interface username and password

The web interface (port 8378) asks for a username and password only when you set your own. The defaults are in `docker-compose.yml`, in the `antseed-ui` service:

```yaml
    environment:
      ANTSEED_UI_USER: antseed
      ANTSEED_UI_PASS: cambiar-esta-clave
```

Change them to your own before exposing the interface outside your local network. The example password does not protect anything: authentication only turns on when you set a real password. In ZimaOS you edit them in the AntSeed app settings; in plain Docker, in the YAML, then recreate the `antseed-ui` container.

## Plain Docker (without ZimaOS)

It also works with Docker and Docker Compose on any Linux, because the app is two containers on host network. You only need to adjust the paths in `docker-compose.yml`:

1. Clone the repo and create the data folder: `mkdir -p data && cp ui.py data/`
2. In `docker-compose.yml`, change `/DATA/AppData/antseed` to the absolute path of your `data` folder, and `/DATA/AppData/hermes/config.yaml` to the path of your Hermes `config.yaml`.
3. Start it: `docker compose up -d`
4. Interface at `http://localhost:8378/`, AntSeed API at `127.0.0.1:8377`.

The `x-casaos` block in the compose file is only for ZimaOS; Docker ignores it. Hermes must also run on host network to reach the local API.

## Hermes

1. Install Hermes Agent from the ZimaOS store.
2. Put the Hermes app on **host network** (app settings), so it reaches `127.0.0.1:8377`.
3. In Hermes, provider `custom`, base URL `http://127.0.0.1:8377/v1`.
4. Open the AntSeed app (port 8378), pick a free primary and fallbacks, and tap **Apply to Hermes**.

## Files

- `docker-compose.yml` — the ZimaOS app (buyer + interface).
- `ui.py` — web interface and applying the selection to Hermes.
- `instalar.sh` — automated installation.

## Hermes version

Tested with **Hermes Agent v1.1.0 (2026.9.24)**, the official ZimaOS store package. In this version, fallbacks can share the same `custom` provider and the same AntSeed address, each with its own model, with no need for separate profiles. In older Hermes versions that could fail on the second or third fallback and require profiles; if that happens to you, update Hermes.

## Notes

- Some "free" models require ANTS staking; the list shows 0 price, but a provider may refuse without staking. Test with the button before leaving one as primary.
- No warranty. Review the compose file before installing it, as with any homelab app.

Made with ❤️ by [Nicolight Copernight](https://nicolightcopernight.com).
San Salvador, El Salvador
