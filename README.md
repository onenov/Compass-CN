<p align="center">
  <img src="assets/compass.svg" alt="Compass 标志" width="96" height="96">
</p>

<h1 align="center">Compass</h1>

<p align="center">
  Compass 是一款基于 Chromium 的开源浏览器，为习惯 Arc 的用户提供另一种选择。<br>
  在侧栏里管理空间、固定标签页和文件夹，无需注册账号即可跨设备同步。
</p>

<p align="center">
  <a href="https://compassbrowser.org">官方网站</a> ·
  <a href="https://compassbrowser.org/#download">下载上游发行版</a> ·
  <a href="https://github.com/Compass-Browser/Compass/issues">上游问题反馈</a> ·
  <a href="https://discord.gg/FGdqyTYhpP">Discord</a> ·
  <a href="ARCHITECTURE.md">架构说明</a> ·
  <a href="CONTRIBUTING.md">贡献指南</a>
</p>

本仓库维护 Compass 的桌面简体中文界面。如需使用本仓库的译文，请参阅[源码构建](#源码构建)。

<a id="what-it-is"></a>

## 主要功能

Compass 沿用 Chromium 的浏览器引擎、扩展系统和安全模型，用侧栏管理标签页。

- **空间。** 将工作、生活等不同用途的标签页分开。每个空间可以设置自己的配色，也可以使用独立的个人资料。
- **固定标签页和文件夹。** 把常用网站固定在侧栏，按需放入多级文件夹，下次打开仍保留原来的布局。
- **分屏。** 在同一个窗口中并排浏览两个标签页。
- **命令栏、链接预览（Peek）和小窗。** 用命令栏快速打开内容，直接预览链接，或在独立的小窗里阅读来自其他应用的链接。
- **自动画中画。** 切换到其他标签页时，正在播放的视频会自动进入画中画。
- **免账号同步。** 设备通过短码配对，数据采用端到端加密。同步服务器无法读取内容，也可以[自行部署](server)。
- **iPhone 版。** 在手机上使用桌面端的空间、标签页、历史记录和密码。[iOS 源码](ios)

<a id="a-personal-project"></a>

## 关于这个项目

Compass 源于上游作者的个人需要。作者将它开源，供有相同需求的人使用。大部分代码借助 AI 编程工具编写，由作者决定实现方式并审查改动。

项目按现状提供，不作担保。软件可能存在缺陷，更新后可能无法正常运行，也可能停止维护。请自行备份重要数据，并自行承担使用风险。

<a id="how-sync-security-works"></a>

### 同步如何保护数据

- **密钥。** 第一台设备生成一个随机的 128 位种子。各设备用 HKDF-SHA256 从种子派生出 Ed25519 密钥和 Chromium 同步所用的自定义加密口令。前者为发往服务器的请求签名，后者用于在设备上加密待上传的数据。
- **服务器可见的信息。** 服务器能看到数据类型、条目 ID、版本、大小、时间，以及设备名称和平台等元数据。同步的具体内容保持加密。
- **设备配对。** 配对码形如 `7-482913`，其中的六位数字只在设备端使用。两台设备通过服务器中转运行 SPAKE2，再用 AES-256-GCM 加密传输种子。输入错误的配对码会终止配对。
- **恢复。** 种子可以表示为 12 个 BIP39 助记词。如果所有设备和助记词都丢失，就无法恢复数据。
- **移除设备。** 每台设备都持有种子。从列表移除设备后，它已有的种子仍然有效。如需生成新种子，请使用“重置同步”。
- **服务器。** 项目没有预设的同步服务器，可部署仓库中的 `server/` 服务。

协议细节见[同步设计文档](docs/design/sync.md)。

<a id="download"></a>

## 下载与更新

正式包发布后可从 [Compass-CN 下载页](https://browser-update.orevx.com/downloads/compass/) 获取。各平台的更新方式如下。

| 平台 | 更新方式 |
|---|---|
| macOS | Sparkle 从自建源获取签名清单和更新包。 |
| Windows x64 | 内置更新器从自建源读取 stable、beta 或 canary 清单，验证大小、SHA-256 和 Ed25519 签名后运行安装程序。 |
| Linux x64 | Flatpak 从自建 OCI 仓库更新，支持 stable、beta 和 canary 分支。tar.xz 需要手动下载新版。 |
| Android ARM64 | 侧载版从自建源下载签名 APK，手动安装更新。Google Play 安装的版本由 Play 分发更新。 |
| iOS | 项目的测试版通过 TestFlight 分发。 |

<a id="building"></a>

## 源码构建

Compass 是完整的 Chromium 分支。首次构建需要约 100 GB 磁盘空间和数小时编译时间。macOS 和 Windows 所需的工具与环境见[构建文档](docs/building.md)。

```sh
tools/compass init            # 安装 depot_tools，检出 config/chromium_version 指定的 Chromium
tools/compass gen debug       # 使用 Compass 的 GN 参数生成 out/Debug
tools/compass build           # 编译 Compass
tools/compass run             # 使用开发用个人资料启动
tools/compass test            # 编译并运行 compass_unittests
```

Chromium 源码默认检出到仓库旁的 `../compass-chromium`，可通过环境变量 `COMPASS_CHROMIUM_DIR` 指定其他位置。iOS 应用（`tools/compass ios`）和[同步服务器](server/README.md)各自独立构建，无需检出 Chromium。

<a id="repository-layout"></a>

## 仓库结构

| 路径 | 内容 |
|---|---|
| `browser/`、`common/`、`components/` | Compass 的 C++ 源码（`//compass/...`） |
| `resources/`、`strings/` | 侧栏、设置、命令栏等 WebUI 及界面文案 |
| `chromium_src/` | 编译时用于覆盖上游实现的文件。[目录说明](chromium_src/README.md) |
| `patches/` | 修改上游源码的小型补丁，每个上游文件对应一份补丁。[目录说明](patches/README.md) |
| `config/`、`build/` | 固定使用的 Chromium 版本、GN 参数和构建配置 |
| `ios/` | Compass 的 iPhone 版 |
| `server/` | 基于 brave/go-sync 的同步服务器 |
| `tools/` | `compass` 命令行工具、发布工具和端到端测试辅助工具 |
| `website/` | compassbrowser.org 网站源码 |
| `docs/` | 构建指南、同步上游改动的说明和设计文档 |

可以从[架构概览](ARCHITECTURE.md)读起，再按功能查阅[设计文档](docs/design)。

<a id="contributing"></a>

## 参与贡献

欢迎报告问题、提出想法或提交拉取请求。参与方式见[贡献指南](CONTRIBUTING.md)。如发现安全问题，请按[安全报告指南](SECURITY.md)私下反馈。

<a id="license"></a>

## 许可证

Compass 与 Chromium 一样采用 [BSD 三条款许可证](LICENSE)。`server/` 中的同步服务器派生自 [brave/go-sync](https://github.com/brave/go-sync)，继续遵循 Mozilla 公共许可证 2.0，详见[服务器许可证](server/LICENSE)和[版权声明](server/NOTICE.md)。Chromium 及其包含的第三方代码保留各自的许可证。

Compass 是独立项目，与 Arc 的开发商 The Browser Company 及 Google 均无隶属关系。

### macOS 自建更新源

正式版的 Sparkle 清单位于 `https://io.orevx.com/update/Browser/Compass/current/mac/appcast.xml`。稳定版、测试版和每日构建共用该清单，完整安装包和差分包位于 `/update/Browser/Compass/<版本>/`。

`compass release publish --no-upload` 在本地准备签名后的安装包和清单，站点目录为 `~/Library/Application Support/Compass-CN Release/public/`。通过 `COMPASS_SPARKLE_KEY_FILE` 指定私钥。桌面版上传使用 `Compass-CN Release/nas-upload.json`，其中配置 NAS 的 `host`、可选的 `port` 和 `key`。首次使用新的本地发布目录时，将 NAS 的 `current/releases.json` 保存到 `public/compass/releases.json` 以承接已有版本。去掉 `--no-upload` 会通过内网暂存文件，并调用 NAS 的 `/vol2/1000/Orevx/.browser-release/nas_release.py` 校验和切换清单。

Windows 用 `tools/compass release publish-win` 生成三个渠道清单，与 macOS 共用签名密钥。Linux 用 `publish-linux` 暂存 tar.xz、Flatpak 包及 OCI 仓库。Android 用 `publish-android` 暂存签名 APK。三者都支持 `--no-upload`，适合在 macOS 或 Linux/WSL 的本地文件系统准备站点文件。首次安装自建 Flatpak 源后可用 `flatpak update` 获取后续版本。
