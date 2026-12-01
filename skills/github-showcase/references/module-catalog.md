# 模块目录

34 个正文模块：6 个核心、12 个条件必需、16 个可选（其中 8 个商业模块）。另有合作说明页与资助按钮配置两个配套模板。数量描述的是内容覆盖，不是要求一页放 34 节。

组合规则见 [composition.md](composition.md)，小白验收见 [beginner-review.md](beginner-review.md)，排版选择见 [layout-recipes.md](layout-recipes.md)。每项完整元数据保存在 [module-library.json](../assets/module-library.json)；可用 `compose_readme.py --describe 模块ID` 单独查看资料要求、位置、缺口处理及验收。

## 核心信息：允许合并

| 模块 | 要回答的问题 | 条件 / 版式 |
| --- | --- | --- |
| [项目定位](../assets/blocks/identity/compact.md) · `identity` | 这是什么，给谁用？ | compact / brand |
| [用途与价值](../assets/blocks/value/bullets.md) · `value` | 它能帮我完成什么？ | bullets / scenarios / table |
| [效果证据](../assets/blocks/evidence/image.md) · `evidence` | 实际效果是什么样？ | image / steps / before-after / code / gallery |
| [主要开始入口](../assets/blocks/action/links.md) · `action` | 我从哪里开始？ | links / steps / command |
| [使用条件与边界](../assets/blocks/requirements/compact.md) · `requirements` | 我能不能用，当前有什么限制？ | compact / table |
| [帮助、维护与许可](../assets/blocks/help-license/compact.md) · `help-license` | 遇到问题找谁，谁维护，可以怎样使用？ | compact / sections |

## 条件必需：根据实际项目判断

| 模块 | 要回答的问题 | 条件 / 版式 |
| --- | --- | --- |
| [第一次成功](../assets/blocks/first-success/default.md) · `first-success` | 第一次做什么，怎样算成功？ | 读者可以执行任务、调用代码或操作资源 |
| [下载与版本选择](../assets/blocks/downloads/default.md) · `downloads` | 多个文件里哪个适合我？ | 存在需帮助选择的多个安装包、系统或版本 |
| [首次配置](../assets/blocks/setup/default.md) · `setup` | 需要准备或填写什么？ | 首次使用需要必要准备、配置、账号或权限 |
| [费用说明](../assets/blocks/costs/default.md) · `costs` | 软件和实际运行分别要花什么？ | 存在软件、宿主或外部服务的实际使用成本 |
| [数据与权限](../assets/blocks/data-permissions/default.md) · `data-permissions` | 数据去哪，为什么要这些权限？ | 会读取、处理、保存或传输用户数据 |
| [常见问题与故障](../assets/blocks/troubleshooting/default.md) · `troubleshooting` | 遇到这个现象该怎么办？ | 存在已知常见使用卡点 |
| [更新、恢复与卸载](../assets/blocks/lifecycle/default.md) · `lifecycle` | 如何升级、保留数据和退出？ | 存在需要管理的安装状态、用户数据或升级迁移 |
| [接入与二次开发](../assets/blocks/developer/default.md) · `developer` | 怎样把它接到我的项目里？ | 主要任务包含集成、扩展或二次开发 |
| [复现与性能依据](../assets/blocks/reproducibility/default.md) · `reproducibility` | 结果如何重现，比较条件公平吗？ | 展示需要复现的研究、评测或性能主张 |
| [贡献、社区与安全反馈](../assets/blocks/community/default.md) · `community` | 如何参与，问题和漏洞怎样反馈？ | 开放社区参与或接收外部贡献 |
| [版本变化与维护状态](../assets/blocks/changelog/default.md) · `changelog` | 现在是哪一版，升级有什么影响？ | 已有公开发行版本需要说明变更 |
| [语言与阅读导航](../assets/blocks/navigation/default.md) · `navigation` | 哪里是我的语言和需要的内容？ | 多语言、多个读者路径或长文需要导航 |

## 可选增强：有用途和事实才加入

| 模块 | 要回答的问题 | 条件 / 版式 |
| --- | --- | --- |
| [适合与不适合](../assets/blocks/fit/default.md) · `fit` | 这个项目适合我吗？ | default |
| [选择理由与比较](../assets/blocks/comparison/default.md) · `comparison` | 为什么选它，有什么取舍？ | default |
| [真实案例与评价](../assets/blocks/cases/default.md) · `cases` | 有人怎样用它？ | default |
| [集成与扩展生态](../assets/blocks/ecosystem/default.md) · `ecosystem` | 它能和哪些工具一起用？ | default |
| [路线图](../assets/blocks/roadmap/default.md) · `roadmap` | 接下来准备做什么？ | default |
| [机制与架构](../assets/blocks/architecture/default.md) · `architecture` | 它如何工作，各部分怎样协作？ | default |
| [项目故事与设计取舍](../assets/blocks/origin/default.md) · `origin` | 为什么做，为什么这样设计？ | default |
| [无障碍与可用性说明](../assets/blocks/accessibility/default.md) · `accessibility` | 我的操作方式是否可用？ | default |
| [支持作者](../assets/modules/01-support.md) · `support` | 谁支持项目，或这里是什么商业关系？ | default |
| [赞助商 Logo 墙](../assets/modules/02-sponsor-wall.md) · `sponsor-wall` | 谁支持项目，或这里是什么商业关系？ | default |
| [分级赞助](../assets/modules/03-sponsor-tiers.md) · `sponsor-tiers` | 谁支持项目，或这里是什么商业关系？ | default |
| [重点赞助](../assets/modules/04-featured-sponsor.md) · `featured-sponsor` | 谁支持项目，或这里是什么商业关系？ | default |
| [横幅广告](../assets/modules/05-ad-banner.md) · `ad-banner` | 谁支持项目，或这里是什么商业关系？ | default |
| [文字广告](../assets/modules/06-ad-text.md) · `ad-text` | 谁支持项目，或这里是什么商业关系？ | default |
| [推广返佣](../assets/modules/07-affiliate.md) · `affiliate` | 谁支持项目，或这里是什么商业关系？ | default |
| [资源支持鸣谢](../assets/modules/08-in-kind.md) · `in-kind` | 谁支持项目，或这里是什么商业关系？ | default |

## 判断边界

“核心”要求信息完整，不要求独立标题；短介绍可以合并定位与价值、入口与首次任务、帮助与许可。条件未知时保持待核对，不以 false 掩盖。模板缺资料时先诚实说明项目现状；有无安装包、账号和权限等产品准备不能靠文案伪造。

8 个商业模块的具体启用与维护规则见 [sponsorship-and-ads.md](sponsorship-and-ads.md)。配套 [合作说明页](../assets/modules/09-partnership-page.md) 和 [FUNDING 配置](../assets/modules/FUNDING.yml.template) 不作为正文覆盖项。
