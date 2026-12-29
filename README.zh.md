<p align="center"><img src="icon.png" width="128" alt="AntSeed"></p>

🌐 [Español](README.md) · [English](README.en.md) · **简体中文**

# 适用于 ZimaOS + Hermes 的 AntSeed

![AntSeed 网页界面：免费模型、主模型和备用模型](interfaz.png)

一款 ZimaOS/CasaOS 应用，在你的家庭实验室中运行 [AntSeed](https://antseed.com) 买家端，并从 [Hermes Agent](https://hermes-agent.nousresearch.com) 使用它，仅使用免费模型。

## 功能

- 以 **0 美元**价格上限运行 `antseed buyer start`：仅免费模型，无需为钱包充值。
- 作为应用出现在 ZimaOS 面板中，带有图标，可随时重启或卸载。
- 网页界面位于 **8378** 端口：实时列出免费聊天模型（价格 0 美元，每 1 小时刷新），可选择主模型和最多 6 个备用模型，并应用到 Hermes 配置。
- 界面内有免费测试按钮。
- 界面支持西班牙语、英语和简体中文（顶部 🌐 选择器）。
- 可选 Gotify/ntfy 通知：当已选模型不再免费提供时通知你。

AntSeed API 位于 `127.0.0.1:8377`，仅本地访问。Hermes 必须运行在主机网络中才能访问它。

## 自动安装

先从 ZimaOS 商店安装 **Hermes Agent** 并保持运行。然后在 ZimaBoard 终端（SSH 或网页终端）中执行：

```sh
git clone https://github.com/nicolight-copernight/antseed-zimaos-hermes.git
cd antseed-zimaos-hermes
sh instalar.sh
```

脚本会创建 `/DATA/AppData/antseed`，复制界面，并用 `casaos-cli` 安装应用。不会触碰其他任何应用。

## 文章与手动指南

- 面向不懂服务器用户的分步文章（西班牙语）：[Modelos de inteligencia artificial gratis en tu casa, sin meter un dólar](https://nicolightcopernight.com/ia-gratis-en-tu-casa-antseed-zimaboard/)。
- 想不用此应用、手动操作？请看早先的手动指南（西班牙语）：[Modelos de IA «ilimitados» y gratis para tu agente Hermes, con AntSeed y un ZimaBoard](https://nicolightcopernight.com/hermes-antseed-18/)。

## 界面用户名和密码

网页界面（8378 端口）仅在你设置自己的密码时才要求用户名和密码。默认值在 `docker-compose.yml` 的 `antseed-ui` 服务中：

```yaml
    environment:
      ANTSEED_UI_USER: antseed
      ANTSEED_UI_PASS: cambiar-esta-clave
```

在将界面暴露到本地网络之外前，请改成你自己的。示例密码不起保护作用：只有设置真实密码后才会启用身份验证。在 ZimaOS 中可在 AntSeed 应用设置中编辑；在纯 Docker 中编辑 YAML，然后重建 `antseed-ui` 容器。

## 纯 Docker（无 ZimaOS）

它也可以在任何 Linux 上用 Docker 和 Docker Compose 运行，因为该应用是主机网络中的两个容器。只需调整 `docker-compose.yml` 中的路径：

1. 克隆仓库并创建数据文件夹：`mkdir -p data && cp ui.py data/`
2. 在 `docker-compose.yml` 中，将 `/DATA/AppData/antseed` 改为你的 `data` 文件夹的绝对路径，将 `/DATA/AppData/hermes/config.yaml` 改为你的 Hermes `config.yaml` 路径。
3. 启动：`docker compose up -d`
4. 界面位于 `http://localhost:8378/`，AntSeed API 位于 `127.0.0.1:8377`。

compose 文件中的 `x-casaos` 块仅供 ZimaOS 使用，Docker 会忽略它。Hermes 也必须运行在主机网络中才能访问本地 API。

## Hermes

1. 从 ZimaOS 商店安装 Hermes Agent。
2. 将 Hermes 应用设为**主机网络**（应用设置），以便访问 `127.0.0.1:8377`。
3. 在 Hermes 中，提供者选 `custom`，基础 URL 填 `http://127.0.0.1:8377/v1`。
4. 打开 AntSeed 应用（8378 端口），选择免费主模型和备用模型，点击**应用到 Hermes**。

## 文件

- `docker-compose.yml` — ZimaOS 应用（买家端 + 界面）。
- `ui.py` — 网页界面及将选择应用到 Hermes。
- `instalar.sh` — 自动安装。

## Hermes 版本

已在 **Hermes Agent v1.1.0 (2026.9.24)**（ZimaOS 商店官方包）上测试。在此版本中，备用模型可共享同一 `custom` 提供者和同一 AntSeed 地址，各用自己的模型，无需单独的配置文件。旧版 Hermes 可能在第二或第三个备用模型时失败并需要配置文件；如遇此情况，请更新 Hermes。

## 说明

- 一些「免费」模型要求质押 ANTS；列表显示价格为 0，但提供者可能在无质押时拒绝。设为主模型前请先用按钮测试。
- 无任何保证。安装前请检查 compose 文件，如同任何家庭实验室应用一样。

由 [Nicolight Copernight](https://nicolightcopernight.com) 用 ❤️ 制作。
萨尔瓦多，圣萨尔瓦多
