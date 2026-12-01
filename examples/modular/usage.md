# 试用与维护

这份说明服务于[新手引导版](guided.md)和[紧凑版](compact.md)。两版介绍同一个 Skill，功能与限制相同。

## 先试用

在 Codex 中打开本仓库，让助手读取 `skills/github-showcase/SKILL.md`，然后要求它为当前项目生成另存的 README 草稿。无需先安装，也不要求你手写模块清单。

成功的首次结果包含：能看懂的用途、一个可执行的开始路径、真实素材或明确缺口、核对说明。它不自动代表项目功能、远程链接与 GitHub 显示已经验收。

## 卡住时

| 现象 | 下一步 |
| --- | --- |
| 助手说找不到 Skill | 检查打开的目录是否包含 `skills/github-showcase/SKILL.md`，或给出该文件的实际位置 |
| 提示找不到 Python | 主要写作不需要 Python；让助手先完成文案。需要运行辅助脚本时，再准备 Python 3.9+ |
| 提示 `File exists` | 改用尚不存在的草稿文件名；脚本不会覆盖现有成果 |
| 提示缺少模块或事实 | 让助手核对项目资料，补齐必要信息；未知条件保持待核对，不伪造答案 |
| 截图、安装包或演示不存在 | 如实说明项目准备状态；不生成假的下载链接或功能演示 |

## 安装更新和移除

希望在后续项目重复调用时，在本仓库终端运行：

```bash
python3 scripts/install_skill.py
```

这会复制 Skill 到 `~/.codex/skills/github-showcase`。已有目标时停止，不覆盖。`--dest` 可以指定最终 Skill 目录。安装后在新会话里用 `$github-showcase` 调用；当前验证覆盖复制行为，新会话自动发现尚未单独验证。

**更新：**先把原 Skill 文件夹复制到单独的备份位置；比较自定义修改。把新版安装到一个新目录，核对后再替换核实属于本 Skill 的旧目录。不提供自动覆盖更新命令。

**移除：**在文件管理器中确认安装目录确实是这个 Skill 后，移到废纸篓；需要时可恢复。没有安装就无需移除全局配置。项目 README、图片和草稿在项目目录中，单独备份，不随 Skill 自动删除。助手的历史与服务端数据按所用服务设置管理。

## 复现两份示例

下面是维护者使用的机械组合工具；日常作者只需描述想要的结果。所有命令在本仓库根目录运行。

```bash
python3 skills/github-showcase/scripts/compose_readme.py \
  --manifest examples/modular/guided.plan.json --check

python3 skills/github-showcase/scripts/compose_readme.py \
  --manifest examples/modular/compact.plan.json \
  --output examples/modular/compact.generated.md
```

输出名必须不存在。`--check` 的 0 表示声明覆盖完整且没有规则警告，2 表示仍有未知条件或需复核的顺序，1 表示输入不合法或缺必要信息。它不判断文案是否真实、清楚、好看。
