# Contributing

新增模板请说明：它服务哪类读者、帮助完成什么任务、与已有模板的阅读路径有什么实质区别。提交原创模板，不复制其他项目的品牌图或 README。

新增模块先更新 `assets/module-library.json`，写清核心 / 条件 / 可选属性、读者问题、资料来源要求、位置、缺口处理与验收。添加对应片段并同步模块目录；推荐组合只引用已有模块。已有模块换一种表达时优先添加版式，不另造同义模块。

`examples/modular/*.plan.json` 是两份模块示例的可复现来源。先生成到新文件并比较，再更新成品；`covers` 需要人工核对语义是否真的覆盖。不要只增加声明来让测试通过。

修改脚本后，从仓库根目录运行：

```bash
python3 -m unittest discover -s tests -v
python3 skills/github-showcase/scripts/check_readme.py README.md --root .
python3 skills/github-showcase/scripts/check_readme.py README.zh-CN.md --root .
```

可以通过 [Issues](https://github.com/bingomu/github-showcase/issues) 提交脱敏反馈，或用 Pull Request 提交修改。安全问题使用 [私密反馈](SECURITY.md)。不承诺固定响应时间；说明一个真实读者问题和实际验证结果，通常比增加模板数量更有帮助。

预览图片已经包含在仓库中，使用 Skill 不需要生成图片。维护预览时，`scripts/build_previews.py` 需要 Pillow 和本机有合法使用权的中文字体；可用 `--font` 指定字体文件。脚本生成的是版式示意，不是 Markdown 渲染器，图片中的结构变化需和示例同步。

`scripts/build_module_preview.py` 使用相同依赖，读取两份模块清单的首屏文字生成组合对比图。它只绘制节选，不证明 GitHub 实际显示效果。

对于模板反馈，附采用的模板、脱敏项目事实、生成结果、实际问题和预期读者。不要提交密钥、真实用户数据或未经许可的素材。
