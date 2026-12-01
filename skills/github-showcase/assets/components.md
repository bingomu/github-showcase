# GitHub 原生组件片段

选用实际需要的片段，替换变量；缺失目标先补齐或移除整个组件。

## 深浅色品牌图

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/hero-light.png">
  <img src="docs/assets/hero-light.png" alt="项目名称与它解决的具体任务">
</picture>
```

## 一张真实效果图

```markdown
![对当前输入执行操作后的真实结果](docs/assets/result.png)

这张图展示了什么；如使用演示数据，在此注明。
```

## 演示入口

```markdown
[![演示封面与文字说明](docs/assets/demo-cover.png)](https://example.org/actual-demo)
```

URL 为格式示意，必须替换为实际可访问的视频；没有视频时仅保留截图。

## 将次要安装方式折叠

```html
<details>
<summary>从源码构建</summary>

这里用正常 Markdown 写确实可用的步骤。空行是有意保留的。

</details>
```

主要安装方式不要藏在折叠内容里。

## 平台或版本限制

```markdown
> [!NOTE]
> 当前版本的明确限制，及它会影响的操作。
```

## 真实 CI 徽章

```markdown
[![CI](https://github.com/OWNER/REPO/actions/workflows/WORKFLOW.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/WORKFLOW.yml)
```

核对仓库、工作流和触发分支，不能只替换名字就声称 CI 通过。

## 赞助与广告

完整片段独立保存在 `modules/`，选型、位置和启用条件见 [赞助与广告模块](../references/sponsorship-and-ads.md)。不要把赞助入口、品牌 Logo 墙和付费广告混成同一排不明关系的徽章。
