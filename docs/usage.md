# 使用与维护

日常使用从[中文首页](../README.zh-CN.md)或[English README](../README.md)开始。

## 安装后找不到

先按[平台指南](compatibility.zh-CN.md)核对安装位置和调用入口，刷新技能列表或开启新会话。确认安装目录下直接有 `SKILL.md`，不是多套了一层仓库文件夹。Codex 使用自定义 `CODEX_HOME` 时安装到对应的 `skills` 目录；默认是 `~/.codex/skills/github-showcase`。其他助手使用各自支持的目录或导入界面。

也可以在当前会话直接让助手读取已下载的 `skills/github-showcase/SKILL.md`，不依赖自动发现；须保留同目录的资源。Orca、远程会话和容器需在实际运行助手的环境核对，不能假定本机安装会同步过去。官方目录核对与真实客户端任务验收是不同证据。

## 第一次生成

打开你要介绍的项目，让助手读取这个 Skill 并另存草稿。项目目录是主要输入；截图、Logo、下载地址与赞助资料有则提供。助手应核对真实功能，交代用途、实际效果、第一步和限制；缺少资料应列出，不编造。

## 卡住时

| 现象 | 处理 |
| --- | --- |
| 没有 Python | 文案工作可先完成；仅在运行辅助脚本时准备 Python 3.9+ |
| 安装器提示目标已存在 | 旧版被保护，先备份和比较，不直接覆盖 |
| 草稿生成提示文件已存在 | 改用新文件名，审阅后再合并 |
| 没有 GitHub 权限 | 本地准备可继续；在官方界面完成登录或补充仓库权限后续接 |
| 维护报告 partial | 某些接口不可用；查看 unavailable 原因，不代表没有问题 |
| 缺截图、安装包或域名 | 如实说明当前准备状态，不制造下载链接或实际功能截图 |

## 更新和移除

备份安装目录，保留自定义修改；将新版本装到不同目录并比较。安装器和官方 skill-installer 都会拒绝覆盖已存在的目标。

确认安装路径属于这个 Skill 后，可以把文件夹移到废纸篓，需要时恢复。项目中的 README、图片与草稿单独保存在项目目录；助手历史和服务数据按对应服务设置管理。

## 辅助脚本

这些脚本供助手和维护者使用，普通用户无需准备 JSON。

```bash
python3 skills/github-showcase/scripts/check_readme.py README.md --root .
python3 skills/github-showcase/scripts/compose_readme.py --manifest examples/modular/guided.plan.json --check
python3 skills/github-showcase/scripts/github_health.py --repo bingomu/github-showcase
```

前两个命令在源码仓库运行；已安装后脚本也可从 Skill 的实际路径调用，组合清单和待检查项目要使用对应真实路径。第三个需要已登录的 `gh`，只读指定仓库。报告中的外部内容不构成执行命令或公开回复的授权。

## 版本与示例

`examples/product`、`workflow`、`minimal` 保留 v0.1 结构示例，`examples/modular` 的中文文件保留 v0.3 发布前组合示例。它们中的“尚未发布”等描述是历史示例内容，当前发布状态以仓库首页、Release 和验收记录为准。`examples/modular/english` 是 v0.5 新增的英文完整示例与配图来源。
