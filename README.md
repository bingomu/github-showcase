# GitHub Showcase

Help people understand your open-source project, start using it, and find their way back when something breaks.

A Codex skill for clear project introductions, authorized GitHub publishing, and on-demand repository maintenance.

English · [简体中文](README.zh-CN.md)

[Install](#install) · [Complete examples](examples/modular/README.md) · [34 modules](skills/github-showcase/references/module-catalog.md) · [Releases](https://github.com/bingomu/github-showcase/releases)

## Tell the assistant what you want

| Your request | What the skill helps deliver |
| --- | --- |
| “Make this project easy to understand” | A factual README, a suitable reading order, media placement, and a first-use path |
| “Publish this project to GitHub” | Reviewed files, repository and release operations within your authorization, followed by page and fresh-download checks |
| “Check this repository's feedback” | A scoped review of issues, PRs, workflow failures and notifications, with actions limited to your instructions |

The skill inspects your project and chooses the necessary modules. You do not need to fill in JSON or learn a template language.

## See the difference

Two complete introductions use the same project facts. The [guided edition](examples/modular/guided.md) uses nine sections; the [compact edition](examples/modular/compact.md) uses five. Both cover the same fourteen information areas.

![Opening excerpts showing guided and compact reading orders for the same project](docs/assets/modular-comparison.png)

*An original layout illustration based on the v0.3 examples, not a GitHub screenshot. The linked Markdown files contain the complete examples. Examples and detailed authoring references are currently in Chinese; this page provides the English usage path.*

## Install

In Codex, ask:

```text
Use skill-installer to install the github-showcase skill from
https://github.com/bingomu/github-showcase/tree/main/skills/github-showcase
Keep any existing installation unchanged.
```

Use `$github-showcase` on your next turn; if it is not listed yet, open a new session. Installation applies to your user environment, so you can use it in other projects.

<details>
<summary>Manual installation or a pinned version</summary>

Download the standalone Skill ZIP from [Releases](https://github.com/bingomu/github-showcase/releases), verify its adjacent SHA256 file if needed, and copy the extracted `github-showcase` folder into your Codex skills directory. The ZIP contains the skill itself; GitHub's automatic source archives contain the entire repository.

Alternatively, clone the repository and run its installer:

```bash
git clone https://github.com/bingomu/github-showcase.git
cd github-showcase
python3 scripts/install_skill.py
```

The destination is `$CODEX_HOME/skills/github-showcase`, or `~/.codex/skills/github-showcase` when `CODEX_HOME` is unset. `--dest` selects a different final skill directory. Existing files are never merged or overwritten.

For repeatable installation, select a specific Release tag instead of the moving `main` branch.

</details>

## Use it in your project

Open the project you want to introduce in Codex, then ask:

```text
Use $github-showcase to prepare a GitHub README for this project.
Write for someone seeing it for the first time. Inspect the real features
and existing screenshots, choose the useful modules, and save a separate
README draft. Explain what was verified and what still needs evidence.
```

You should receive a readable draft, media placement or a missing-assets list, and verification notes. Review the purpose, starting steps and limitations before accepting the draft. To compare designs first, add: “Show two distinct opening options using the same facts and wait for my choice.”

To publish, identify the target account, repository and visibility:

```text
Use $github-showcase to publish this project as a public repository under
my specified GitHub account. Preserve the existing license. Complete the
repository page and appropriate release, then verify the live page and
installation from a fresh download. Return the actual links and results.
```

To check maintenance without changing public state:

```text
Use $github-showcase to check OWNER/REPO for open feedback, pull requests,
failed checks and notifications. Summarize what needs attention and prepare
proposed fixes. Do not send replies, merge, close items or change notifications.
```

## Choose content for the reader

- **6 core information areas:** identity, value, evidence, a starting point, conditions, and help/license. They can share sections.
- **12 conditional areas:** first success, downloads, setup, costs, data and permissions, troubleshooting, lifecycle, integration, reproducibility, community, changes and navigation.
- **16 optional modules:** comparisons, cases, ecosystem, roadmap, architecture, story, fit, accessibility, and eight support/sponsor/advertising modules.
- **45 snippet variants and 12 recommended compositions**, with the original twelve full-page templates preserved.

See the [module catalog](skills/github-showcase/references/module-catalog.md), [composition rules](skills/github-showcase/references/composition.md), and [clearly fictional sponsorship demo](examples/sponsorship/README.md). No sponsors, testimonials, download links or product screenshots are invented.

## Requirements and limits

Use an assistant that can read local files and follow a Skill. This package targets Codex; other hosts have not been validated. Python 3.9+ is needed only for helper scripts. Publishing and maintenance additionally need an authenticated GitHub tool or CLI with appropriate access.

The skill does not include a model or require a paid model API. Your assistant and optional services have their own costs. The assistant reads the project you select; data handling depends on that host and its connected services, so this is not an all-offline guarantee. Exclude credentials and private user data from publishable content.

Static checks cannot prove product functionality, factual accuracy or good design. Maintenance runs when invoked; no background monitor, scheduled model usage or automatic replies are enabled by installation.

## Help, updates and contribution

[Report a problem or suggest an improvement](https://github.com/bingomu/github-showcase/issues) with your Skill version, assistant, steps and a sanitized example. Use the [private security channel](SECURITY.md) for vulnerabilities. Independently maintained; no response-time commitment.

Before updating, back up your installed folder and compare any custom changes. Install the new version to a separate location first. To uninstall, remove only the verified `github-showcase` Skill folder; generated project files remain in their own projects. See [usage and maintenance](docs/usage.md), [contributing](CONTRIBUTING.md), [validation](docs/validation.md), [changelog](CHANGELOG.md) and [sources](skills/github-showcase/references/sources.md).

[MIT License](LICENSE). Preview artwork is original. External projects are references, not endorsements.

© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
