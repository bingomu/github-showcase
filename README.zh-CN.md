# GitHub Showcase

把做好的工具，介绍成别人看得懂、知道怎样开始的 GitHub 项目。

一个用于制作项目介绍、按授权完成 GitHub 发布，以及按需检查项目反馈的通用 Agent Skill。

可用于 **Codex、Claude Code、DeepSeek Harness、Antigravity、WorkBuddy、ZCode、Kimi Code**，以及 **Orca** 等工作台中运行的助手。[查看对应的安装方式](docs/compatibility.zh-CN.md)。

[English](README.md) · 简体中文

[安装使用](#开始使用) · [完整示例](examples/modular/README.md) · [34 个模块](skills/github-showcase/references/module-catalog.md) · [版本下载](https://github.com/bingomu/github-showcase/releases)

## 你说目标，助手负责完成

| 你可以这样说 | 会得到什么 |
| --- | --- |
| “让人一眼看懂这个项目” | 基于真实功能的 README、图文安排和新手开始路径 |
| “把这个项目发布到 GitHub” | 授权范围内的仓库与版本发布、实际页面检查和全新下载验证 |
| “检查这个项目的新反馈” | 问题、修改请求、失败检查和通知摘要，以及范围内的处理结果 |

助手读取项目，选择必要模块并完成内容；你不用手选所有模块，也不用填写 JSON。

## 先看同一个项目的两种介绍

[新手引导版](examples/modular/guided.md)用 9 个区块，先看成果再开始；[紧凑直达版](examples/modular/compact.md)用 5 个区块，合并相关信息。两版交代相同的 14 类必要信息。

![同一项目的新手引导与紧凑直达两种阅读顺序](docs/assets/modular-comparison.png)

*基于 v0.3 示例的原创首屏排版示意，非 GitHub 实际截图。完整成品见上方 Markdown 链接。*

## 开始使用

安装一次，后续在不同项目里使用。直接对当前助手说：

```text
请为当前使用的助手安装下面仓库里的 github-showcase Skill：
https://github.com/bingomu/github-showcase/tree/main/skills/github-showcase
按这个助手支持的安装方式处理，已有安装时保留原内容。
完成后确认当前会话能加载这个 Skill。
```

使用图形导入的应用，可从[版本下载](https://github.com/bingomu/github-showcase/releases)获取独立 Skill ZIP。**WorkBuddy** 在「技能 → 添加技能 → 上传技能」导入；**Orca** 按当前会话运行的助手安装。[平台指南](docs/compatibility.zh-CN.md)列出了各自路径和入口。

加载后直接说“用 github-showcase……”即可。Codex 也可用 `$github-showcase`，Claude Code 用 `/github-showcase`，Kimi Code 用 `/skill:github-showcase`。用户级安装可以在同一机器的不同项目中复用。

<details>
<summary>手动安装或固定版本</summary>

从[版本下载](https://github.com/bingomu/github-showcase/releases)获取独立 Skill ZIP，需要时用相邻 SHA256 文件校验；把解压出的 `github-showcase` 文件夹放入对应助手的 skills 目录。这个 ZIP 只包含 Skill，GitHub 自动提供的源码压缩包则包含整个仓库。

也可以克隆仓库，在本仓库终端运行安装器：

```bash
git clone https://github.com/bingomu/github-showcase.git
cd github-showcase
python3 scripts/install_skill.py --host claude-code
```

把 `claude-code` 换成 `codex`、`deepseek-harness`、`antigravity`、`zcode` 或 `kimi-code`。`--dry-run` 只查看安装位置；`--dest` 指定最终 Skill 文件夹。为兼容旧用法，不传 `--host` 时仍使用 Codex 和 `CODEX_HOME`。已有目录不会被合并或覆盖。WorkBuddy 使用上传入口，Orca 使用会话助手的安装方式。需要固定版本时使用具体 Release tag。

</details>

## 打开自己的项目，直接提出需求

在所用助手中打开准备介绍的工具目录，然后说：

```text
用 github-showcase 为这个项目制作中文 GitHub 介绍，配图也使用中文。
面向第一次接触它的人，核对真实功能和已有截图，选择必要模块。
另存 README 草稿，保留现有内容，说明已验证和待补充的地方。
```

完成后，你应拿到一份能看懂用途、找到开始方式和限制的草稿，以及图文安排或缺失素材清单。想先挑风格，可以补一句：“用相同资料给我两套明显不同的首屏，等我选择后再完成。”

**准备发布时**：指定账号、仓库名称和是否公开，再说：

```text
用 github-showcase 把这个项目发布到我指定的 GitHub 账号，创建公开仓库。
保留已有许可证，完成项目介绍和需要的版本发行。
打开实际页面核对，并从 GitHub 全新下载验证安装，最后给我链接和结果。
```

**后续检查时：**

```text
用 github-showcase 检查 OWNER/REPO 的问题反馈、修改请求、失败检查和通知。
先整理需要处理的事项并准备修复，不发送回复、不合并、不关闭问题、不修改通知状态。
```

需要执行这些操作时，在任务中说明允许的范围；已有授权不会因为使用 Skill 而被反复要求确认。

## 内容按项目组合

- **6 类核心信息**：定位、价值、效果、入口、条件、帮助与许可，可合并在同一区块。
- **12 类条件必需信息**：第一次成功、下载选择、配置、费用、数据权限、排错、更新卸载、接入开发、复现、社区、版本与导航。
- **16 类可选内容**：适用人群、比较、案例、生态、路线图、架构、故事、无障碍，以及 8 个赞助与商业模块。
- **45 个片段和 12 种推荐组合**，保留原有整页模板。

查看[模块目录](skills/github-showcase/references/module-catalog.md)、[组合规则](skills/github-showcase/references/composition.md)和[赞助广告演示](examples/sponsorship/README.md)。演示中的商业资料明确为虚构；正式介绍只使用真实关系和素材。

## 使用条件

需要能读取本地文件并执行 Skill 的助手，核心包不依赖特定厂商。各平台的官方接入方式与实际运行验收分别记录在[平台指南](docs/compatibility.zh-CN.md)和[验收记录](docs/validation.md)，不把兼容格式等同于每个客户端都已实测。辅助脚本需要 Python 3.9+。发布与维护还需要具备对应权限的 GitHub 连接或已登录 CLI。

Skill 不自带模型，也没有必需的付费模型 API；助手订阅和可选外部服务另计。助手会读取指定项目，数据处理取决于宿主和所接服务，不能据此承诺全部离线。准备公开的内容应排除凭据和真实用户数据。

静态检查不能证明功能、事实与审美全部合格。维护只在调用时运行；安装不会开启后台监听、定时付费调用或自动回复。

## 反馈、更新与移除

[反馈问题或建议](https://github.com/bingomu/github-showcase/issues)时，附版本、使用的助手、步骤和脱敏例子。漏洞使用[私密安全反馈](SECURITY.md)。项目由个人维护，不承诺固定响应时间。

更新前备份旧 Skill，比较自己的修改，再把新版安装到独立位置。移除时只删除核实属于本 Skill 的目录；各项目中生成的文案与图片不会随之删除。详见[使用与维护](docs/usage.md)、[贡献说明](CONTRIBUTING.md)、[验收记录](docs/validation.md)、[版本变化](CHANGELOG.md)和[参考来源](skills/github-showcase/references/sources.md)。

采用 [MIT License](LICENSE)。预览图为原创，外部项目仅作参考。

© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
