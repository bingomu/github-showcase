# 在不同助手中使用

GitHub Showcase 使用通用 `SKILL.md` 目录格式。完整保留 `references`、`assets`、`scripts` 等资源，助手即可按需读取；核心流程不依赖 Codex API 或专属工具。`agents/openai.yaml` 只是可选的 Codex 界面信息。

最简单的方式是让当前助手按[首页安装提示](../README.zh-CN.md#开始使用)处理。需要手动安装时，从 [Release](https://github.com/bingomu/github-showcase/releases) 下载独立 Skill ZIP，按下面对应入口导入或复制解压后的文件夹。

| 使用的助手 | 用户级安装位置或入口 | 调用方法 |
| --- | --- | --- |
| Codex | `$CODEX_HOME/skills/github-showcase`，默认 `~/.codex/skills/github-showcase` | `$github-showcase` 或直接说名称 |
| Claude Code | `~/.claude/skills/github-showcase` | `/github-showcase` 或直接说名称 |
| DeepSeek Harness | `$DSH_HOME/skills/github-showcase`，默认 `~/.dsh/skills/github-showcase`；需要启用文件系统技能提供器 | 让助手加载 `github-showcase` |
| Antigravity | `~/.gemini/config/skills/github-showcase`；适用于当前 App、CLI 和 IDE 文档中的通用位置 | 直接说名称，App 也可通过 `@` 选择 |
| WorkBuddy | 「技能 → 添加技能 → 上传技能」，选择独立 Skill ZIP | 确认已启用后直接说名称 |
| ZCode | `~/.zcode/skills/github-showcase`；也可在「设置 → 技能 → 导入」选择已有安装 | `$github-showcase` 或在技能页选择 |
| Kimi Code | 通用目录依次取第一个已存在的 `~/.config/agents/skills`、`~/.agents/skills`，其下放 `github-showcase` | `/skill:github-showcase` 或直接说名称 |
| Orca 等第三方工作台 | 按会话实际运行的 Codex、Claude Code 等助手安装 | 使用对应助手的入口，并在该会话确认可见 |

这里列的是官方文档支持的接入方式。Codex 的实际使用与独立包下载已验收；其他客户端不因目录格式兼容就标记为全部实测。来源与核对日期见随包的[英文平台指南](../skills/github-showcase/references/hosts.md#documentation-checked-on-2026-12-01)。

## 安装器

在源码仓库中运行，例如：

```bash
python3 scripts/install_skill.py --host claude-code --dry-run
python3 scripts/install_skill.py --host claude-code
```

将 `claude-code` 换成 `codex`、`deepseek-harness`、`antigravity`、`zcode` 或 `kimi-code`。`--dry-run` 只显示位置，`--dest` 可指定最终 Skill 文件夹。已有安装会保留，不覆盖、不合并。Kimi 安装器沿用已存在的通用目录，避免新建优先级更高的空目录而隐藏其他技能；品牌目录中的同名 Skill 可能优先，须检查会话实际加载的副本。

WorkBuddy 桌面版使用上传入口，不套用 CodeBuddy CLI 的目录。Orca 没有在这里假定一个通用安装路径；若会话跑在 SSH 主机、容器或云端，需要安装到那个环境。项目级 Skill 还需确认当前工作树实际可见。

## 所有助手都能理解的说法

```text
用 github-showcase 为这个项目写中文 GitHub 介绍，图内文字和图注也用中文。
先核对真实功能和已有素材，选择必要模块，另存 README 草稿。
告诉我已验证的内容和还缺的证据。
```

自动发现失败时，让助手直接读取已下载的 `github-showcase/SKILL.md` 的实际路径。能读取文件是备用入口，不等于已经验证自动发现。发布和维护仍需宿主提供相应 GitHub 权限；看实际页面还需可用浏览器。安装不会自动开启机器人、后台任务或公开回复。
