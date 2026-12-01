# GitHub Showcase

把做好的工具，介绍成别人看得懂、知道怎样开始的 GitHub 项目。

[English](README.md) · 简体中文

[查看三套完整示例](examples/README.md) · [浏览 12 种模板](skills/github-showcase/references/template-catalog.md) · [开始使用](#开始使用)

![12 种 README 结构预览，分别面向产品、终端、开发库、前后对照、工作流、作品集、本地工具、研究、资源集、平台、极简和创作故事](docs/assets/template-gallery.png)

*上图是本项目原创的结构示意，并非 GitHub 实际页面截图。*

## 交给它一个项目，拿回一套介绍

你提供项目目录、希望服务的读者，以及已有截图或演示。Skill 读取项目事实，选择内容结构，完成文案与素材编排，再检查文件、图片路径和待验证事项。

- **12 种不同的阅读路径**：桌面工具先看效果；CLI 先看命令与输出；库先看调用；资源集先找入口。
- **结构、视觉与语言分别选择**：同一项目可以用不同方式介绍，支持分开的中英文 README。
- **图文有依据**：真实截图、有效下载入口、可核对的功能与限制；缺素材时明确指出。
- **可按需交付发布材料**：仓库简介、topics 建议、社交预览图安排、Release 文案和贡献说明。
- **赞助与商业模块**：支持作者、赞助商 Logo 墙、分级与重点赞助、横幅 / 文字广告、推广链接和资源鸣谢；另附合作说明页与资助按钮配置模板。[查看演示](examples/sponsorship/README.md)。
- **保留现有内容**：局部改动保持局部范围；不为了套模板覆盖用户手写说明。

## 先看同一个项目的三种介绍

| 版本 | 先让读者看到 | 完整文件 |
| --- | --- | --- |
| 产品展示 | 多模板的效果与可用内容 | [产品版](examples/product/README.md) |
| 工作流 | 一句话请求与最终拿回的文件 | [工作流版](examples/workflow/README.md) |
| 极简 | 最短使用方式与边界 | [极简版](examples/minimal/README.md) |

三份示例使用 GitHub Showcase 自身的真实文件与功能，便于直接比较。它们是候选表达方式，不是三种不同产品。

当前示例与创作说明以中文为主，模板骨架标题为英文；助手按用户要求翻译并填写，支持中英文成品。仓库首页提供完整中英文版本。

## 开始使用

需要能读取本地文件的 Skill 兼容助手；这里提供 Codex 用法。Skill 不自带模型。Python 3.9+ 只用于两个可选辅助脚本。

**先试用，不安装：**在本仓库打开 Codex，输入：

```text
请读取 skills/github-showcase/SKILL.md，按照它为当前项目制作 GitHub 项目介绍。
先检查真实功能与素材，推荐一个模板；交付中文 README 草稿和图片安排。
```

**安装到 Codex：**在本仓库运行：

```bash
python3 scripts/install_skill.py
```

安装器把独立的 Skill 文件夹复制到 `~/.codex/skills/github-showcase`，目录已存在时拒绝覆盖。自定义位置可用 `--dest`；它指向最终 Skill 文件夹。安装后在新的 Codex 会话中调用：

```text
用 $github-showcase 为这个工具制作中英文 GitHub README。
先给我两套明显不同的首屏，使用相同素材，等我选择后再完成。
```

本次开发没有自动安装到用户的全局 Skill 目录。

## 根据你需要的结果使用

| 你可以这样说 | 会完成什么 |
| --- | --- |
| “检查 README，先不要改” | 事实、结构、链接与素材问题清单 |
| “为这个工具写介绍” | 合适模板、文案、图文编排与本地草稿 |
| “只修安装说明” | 核对并修改该部分 |
| “准备开源发布材料” | 按项目需要提供 README、About、topics、发布文案等 |

## 辅助脚本

检查本仓库首页：

```bash
python3 skills/github-showcase/scripts/check_readme.py README.md --root .
```

用已写好的 Markdown 事实填充模板：

```bash
python3 skills/github-showcase/scripts/render_template.py \
  skills/github-showcase/assets/templates/11-minimal.md \
  --facts examples/minimal/facts.json \
  --output examples/minimal/README.generated.md
```

脚本拒绝覆盖已有输出。`facts.json` 是机械填充示例，主要创作由助手根据 Skill 完成；不要求用户手写 JSON。

## 当前状态与边界

当前为 **v0.2.0 本地版**，补充了赞助与商业合作模块。已准备模板、示例与检查工具，尚未在 GitHub 公开发布，也尚未通过用户真实工具的首次试用。

- 检查器只检查常见 Markdown / HTML 链接、图片替代文字、局部路径、未填变量等；不是完整 Markdown 解析器，不联网检测外链，不验证产品功能。
- PNG 预览用于比较结构，不等于 GitHub 页面渲染验收。
- Skill 没有必需的付费 API；助手订阅、可选图片生成或外部服务按各自费用计算。
- 发布、推送、创建 Release 和设置仓库资料遵循用户当前授权；模板不会自行执行。
- 仅在 Codex 工作流中准备并检查过包结构；其他兼容助手尚未验证。

## 参与和反馈

见 [贡献说明](CONTRIBUTING.md)、[项目看板](TASKS.md)、[验收记录](docs/validation.md) 和 [参考来源](skills/github-showcase/references/sources.md)。最有价值的反馈是一份实际项目、采用的模板和读者在哪一步看不懂或用不起来。

本项目采用 [MIT License](LICENSE)。示例图形为原创；外部项目仅作研究参考。

© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
