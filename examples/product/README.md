# GitHub Showcase

为做好的工具，做一份别人看得懂、知道怎样开始的 GitHub 介绍。

[选择模板](../../skills/github-showcase/references/template-catalog.md) · [开始使用](../../README.zh-CN.md#开始使用)

![12 种 README 内容结构总览](../../docs/assets/template-gallery.png)

*原创结构示意，不是 GitHub 页面截图。*

## 你的项目可以这样介绍

- 桌面工具：先展示真实操作效果，再给下载或构建路径。
- 命令行工具：先放一个有用的命令和输出，再解释常用参数。
- AI Skill：先展示用户的请求与最终交付，再交代依赖和边界。

## 一次完整任务

把本地项目交给 Codex。它按 Skill 读取真实功能与素材，选择一种内容模板，编写文案，并安排截图、示例和主要入口。需要时再补仓库简介、topics 和 Release 草稿。

## 开始使用

在本仓库打开 Codex，输入：

```text
请读取 skills/github-showcase/SKILL.md，为当前项目编写中文 README 草稿。
先看真实功能和现有素材，选择合适模板；说明还缺哪些验证。
```

要在其他项目中使用，见 [安装说明](../../README.zh-CN.md#开始使用)。

## 使用前知道这些

需要能读取本地文件的助手。Skill 本身不要求付费 API；可选脚本需要 Python 3.9+。它不会把模拟图当成真实功能，也不会把准备草稿当成已公开发布。当前是本地 v0.1.0，真实工具试用仍待完成。

[贡献说明](../../CONTRIBUTING.md) · [MIT License](../../LICENSE)
