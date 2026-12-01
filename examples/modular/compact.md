# GitHub Showcase

为准备开源的工具作者制作清楚、好读的 GitHub 介绍：从项目事实和已有素材，生成 README 草稿与图文安排。

34 个模块按需选择，12 种组合提供起点。你说明想要的结果，助手负责选模块、写内容和检查；不必填写 JSON。

需要可读取本地文件的 Codex 或兼容助手；Skill 不自带模型。无需先安装，辅助脚本才需 Python 3.9+。Skill 无必需的付费 API，助手及外部服务另计费用。助手会读取指定项目，数据去向取决于宿主与服务设置；先排除凭据和用户资料。

## 开始

在 Codex 中打开本仓库，发送：

```text
请读取 skills/github-showcase/SKILL.md，为当前项目制作中文 GitHub 介绍草稿。
先核对真实功能，选择适合新手的模块；已有截图优先使用，缺少的素材列出来。
把草稿另存为 README.draft.md，保留现有 README；完成后说明核对结果。
```

然后打开 `README.draft.md`，确认用途、开始方式和待验证事项都写清楚。需要逐步说明，读[新手引导版](guided.md)；[English overview](../../README.md)。

## 查看成品与可选内容

[同项目引导版](guided.md) · [赞助与广告示例（虚构演示）](../sponsorship/README.md) · [34 个模块](../../skills/github-showcase/references/module-catalog.md)

这些文件展示阅读顺序与可用内容；商业模块有真实关系才加入，图片与效果必须有事实依据。

**使用与维护：**找不到 Skill 时先核对当前目录；脚本拒绝覆盖已有输出，改用新草稿名。可选安装、备份更新和移除方式见[维护说明](usage.md#安装更新和移除)；项目成果单独保存，移除 Skill 不会自动删除。

**v0.3.0 本地版。**尚未公开发布，真实工具首次试用与 GitHub 渲染待验，详见[验收记录](../../docs/validation.md)。按[贡献说明](../../CONTRIBUTING.md)准备本地修改；尚无公开 Issue 或安全反馈渠道，不公开漏洞细节、凭据与用户数据。

[MIT License](../../LICENSE)。© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
