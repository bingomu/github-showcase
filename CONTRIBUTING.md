# Contributing

新增模板请说明：它服务哪类读者、帮助完成什么任务、与已有模板的阅读路径有什么实质区别。提交原创模板，不复制其他项目的品牌图或 README。

修改脚本后，从仓库根目录运行：

```bash
python3 -m unittest discover -s tests -v
python3 skills/github-showcase/scripts/check_readme.py README.md --root .
python3 skills/github-showcase/scripts/check_readme.py README.zh-CN.md --root .
```

可以先在本地提交修改。仓库尚未公开时没有可用的公开 Issue 入口；不要把规划中的仓库 URL 当成已存在地址。

预览图片已经包含在仓库中，使用 Skill 不需要生成图片。维护预览时，`scripts/build_previews.py` 需要 Pillow 和本机有合法使用权的中文字体；可用 `--font` 指定字体文件。脚本生成的是版式示意，不是 Markdown 渲染器，图片中的结构变化需和示例同步。

对于模板反馈，附采用的模板、脱敏项目事实、生成结果、实际问题和预期读者。不要提交密钥、真实用户数据或未经许可的素材。
