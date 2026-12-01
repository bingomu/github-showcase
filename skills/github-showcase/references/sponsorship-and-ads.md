# 赞助、支持与商业合作模块

这些模块可以加入任意一种适合的 README 结构。按项目需要选择，不默认全加。没有合作资料时，先完成其他内容；在交付说明中列出可启用模块和所缺资料，不要求用户先完成商业配置。

## 模块与启用条件

| 模块 | 可用模板 | 何时使用 | 需要什么 |
| --- | --- | --- | --- |
| 支持作者 / 项目 | [01-support](../assets/modules/01-support.md) | 接受自愿资助 | 已开通的入口、真实用途；没有权益就不暗示有 |
| 赞助商 Logo 墙 | [02-sponsor-wall](../assets/modules/02-sponsor-wall.md) | 有多家已确认的赞助商 | 获准展示的名称、Logo、链接与有效状态 |
| 分级赞助 | [03-sponsor-tiers](../assets/modules/03-sponsor-tiers.md) | 已有明确的赞助等级或展示约定 | 实际等级和成员，不自动编金银铜、金额或承诺 |
| 单个赞助商重点展示 | [04-featured-sponsor](../assets/modules/04-featured-sponsor.md) | 一个主要支持者需单独介绍 | 关系类型、Logo、一句相关介绍、有效链接 |
| 横幅广告 | [05-ad-banner](../assets/modules/05-ad-banner.md) | 已确认的、与项目相关的付费展示 | 静态图、目标 URL、广告标识、展示期限 |
| 简洁文字广告 | [06-ad-text](../assets/modules/06-ad-text.md) | 不适合大图或需要克制的 README | 广告标识、一句话价值、目标 URL |
| 推广 / 联盟链接 | [07-affiliate](../assets/modules/07-affiliate.md) | 存在真实返佣关系 | 明确的利益关系、实际条款与链接；无凭据不写优惠 |
| 资源支持 / 鸣谢 | [08-in-kind](../assets/modules/08-in-kind.md) | 有云资源、测试设备、设计等支持 | 实际提供内容、名称和许可；不自动归为现金赞助 |
| 合作说明页 | [09-partnership-page](../assets/modules/09-partnership-page.md) | 用户希望公开接受合作 | 项目受众、实际可提供的位置、联系入口和维护安排 |
| GitHub 资助按钮 | [FUNDING.yml.template](../assets/modules/FUNDING.yml.template) | 已有项目资助账户且希望显示按钮 | 账户或资助 URL；不能把广告购买页填入该配置 |

模板使用现有 `render_template.py` 填入已审阅的事实，也可由助手直接编写。模块有独立标题，翻译为正文语言；避免插入后出现重复的“支持我们”或同一品牌反复曝光。

## 放在什么位置

| 模块 | 默认位置 | 需要调整时 |
| --- | --- | --- |
| 支持作者 | 使用说明之后、贡献或页尾附近 | 标题附近最多放一个克制的支持入口 |
| Logo 墙 / 分级赞助 | README 后段独立章节 | 主要赞助商可在简介后放简短致谢，完整列表后置 |
| 重点赞助 / 广告 | 一处明确标识的独立区块 | 优先在核心示例或快速开始之后；已有展示合同优先核对具体位置 |
| 推广链接 | 与其解决的具体任务相邻 | 不能作为隐藏的唯一安装或下载入口 |
| 合作说明 | 正文一句入口，详情独立页 | 没有公开联系入口时先交本地草稿 |

对于 CLI、SDK、极简模板，优先文字支持或短赞助行；不要让用户滚过广告才能看到最小命令。产品和作品集模板可采用图片，但应保证正文主图和合作横幅用途清楚。多赞助商在手机上不应挤成不可辨认的小 Logo。

这些是版式建议，不是替用户承诺的商业权益。不要擅自承诺首屏、独家、永久展示、流量、点击、响应时限或维护工作。

## 具体排版

Logo 墙可用多个普通链接图片，统一最大高度和视觉面积，避免宽窄 Logo 被拉伸；少量时一行，多时自然换行或分组。示例的单个 Logo 片段如下，替换目标和素材后才可交付：

```html
<a href="https://example.org/sponsor">
  <img src="docs/assets/sponsor-logo.png" alt="实际赞助商名称" height="48">
</a>
```

没有 Logo 时用文字名称链接，不临时捏造品牌标志。确保真实 Logo 在深浅色上可读；必要时依品牌规范使用留白底板或提供深浅色版本。

广告使用一张可点击的静态图或一段文字，在图外标明“广告 / Paid advertisement”，让屏幕阅读器也能读到关系。不要把广告图画成下载按钮、项目官方功能或用户评价。普通赞助可用“项目赞助商 / Project sponsor”；附返佣的推荐应就近说明利益关系。

## `.github/FUNDING.yml`

根据现有文件合并需要的条目，不覆盖其他平台。只启用已验证的平台和账户；模板中未填的行删除，不能把所有平台默认启用。配置放在默认分支的 `.github/FUNDING.yml`；文件写好、提交成功、Sponsor 按钮实际可见是三种不同状态，按实际验收结果报告。

GitHub 官方说明资助链接用于直接支持开源项目，不支持把它用作广告入口。README 的合作广告与 Sponsor 按钮分别处理。[官方说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)

## 持续维护

在内部工作记录保留品牌、关系类型、展示区块、素材来源、目标 URL、有效期 / 复核日期与负责人。价格、合同、联系人私人信息不默认放到公开仓库。

到期或撤回时，根据约定移除商业展示，或移到明确标注的历史鸣谢；保存 Git 历史即可，不把过期支持者继续表述为当前赞助商。双语同步修改。更新链接与素材后检查当地文件路径和实际目标，不能用静态检查代替付款账户、合同或品牌授权核验。

## 平台规则

GitHub 允许 README 中与项目相关的静态图片、链接和推广文字，同时要求项目内容不以广告为主。不能在别人的 Issue 等位置投放商业垃圾信息。使用静态模块，不嵌广告脚本或跟踪像素。[Advertising on GitHub](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies#10-advertising-on-github)

核验日期：2026-12-01。此处记录平台约束与编辑方法，不代替具体合作条款。
