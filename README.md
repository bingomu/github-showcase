# GitHub Showcase

Help people understand your open-source project, start using it, and find their way back when something breaks.

A portable Agent Skill for clear project introductions, authorized GitHub publishing, and on-demand repository maintenance.

Use it with **Codex, Claude Code, DeepSeek Harness, Antigravity, WorkBuddy, ZCode, Kimi Code**, and the assistants running inside **Orca** or other workbenches. [Choose your installation route](skills/github-showcase/references/hosts.md).

English · [简体中文](README.zh-CN.md)

[Install](#install) · [Complete examples](examples/modular/english/guided.md) · [34 modules](skills/github-showcase/references/module-catalog.md) · [Releases](https://github.com/bingomu/github-showcase/releases)

## Tell the assistant what you want

| Your request | What the skill helps deliver |
| --- | --- |
| “Make this project easy to understand” | A factual README, a suitable reading order, media placement, and a first-use path |
| “Publish this project to GitHub” | Reviewed files, repository and release operations within your authorization, followed by page and fresh-download checks |
| “Check this repository's feedback” | A scoped review of issues, PRs, workflow failures and notifications, with actions limited to your instructions |

The skill inspects your project and chooses the necessary modules. You do not need to fill in JSON or learn a template language.

## See the difference

Two complete English introductions use the same project facts. The [guided edition](examples/modular/english/guided.md) uses nine sections; the [compact edition](examples/modular/english/compact.md) uses five. Both cover the same fifteen information areas.

![English opening excerpts showing guided and compact reading orders for the same project](docs/assets/modular-comparison.en.png)

*An original layout illustration, not a GitHub screenshot. The linked English Markdown files contain the complete examples. Detailed editorial references and the historical Chinese examples remain available in Chinese.*

## Install

Ask your assistant to install the Skill for the application you are using:

```text
Install the github-showcase skill for this assistant from
https://github.com/bingomu/github-showcase/tree/main/skills/github-showcase
Follow this assistant's supported installation method. Keep any existing
installation unchanged, and verify that the session can load the skill.
```

If your app provides an import interface, download the standalone Skill ZIP from [Releases](https://github.com/bingomu/github-showcase/releases). In **WorkBuddy**, use Skills → Add skill → Upload skill. In **Orca**, install for the assistant running your session. The [host guide](skills/github-showcase/references/hosts.md) gives each platform's path and invocation.

Once loaded, ask “Use github-showcase…” in your project. Codex also accepts `$github-showcase`, Claude Code `/github-showcase`, and Kimi Code `/skill:github-showcase`. User-level installations can be reused across projects on that machine.

<details>
<summary>Manual installation or a pinned version</summary>

Download the standalone Skill ZIP, verify its adjacent SHA256 file if needed, and copy the extracted `github-showcase` folder into your host's documented skills directory. The ZIP contains the skill itself; GitHub's automatic source archives contain the entire repository.

Alternatively, clone the repository and run its installer:

```bash
git clone https://github.com/bingomu/github-showcase.git
cd github-showcase
python3 scripts/install_skill.py --host claude-code
```

Replace `claude-code` with `codex`, `deepseek-harness`, `antigravity`, `zcode`, or `kimi-code`. Use `--dry-run` to inspect the destination or `--dest` for an exact final skill directory. No host option preserves the earlier Codex default and `CODEX_HOME` behavior. Existing files are never merged or overwritten. WorkBuddy uses its upload interface; Orca uses the selected assistant's route.

For repeatable installation, select a specific Release tag instead of the moving `main` branch.

</details>

## Use it in your project

Open the project you want to introduce in your assistant, then ask:

```text
Use github-showcase to prepare an English GitHub README for this project.
Write for someone seeing it for the first time. Inspect the real features
and existing screenshots, choose the useful modules, and save a separate
README draft with English illustrations and captions.
Explain what was verified and what still needs evidence.
```

You should receive a readable draft, media placement or a missing-assets list, and verification notes. Review the purpose, starting steps and limitations before accepting the draft. To compare designs first, add: “Show two distinct opening options using the same facts and wait for my choice.”

To publish, identify the target account, repository and visibility:

```text
Use github-showcase to publish this project as a public repository under
my specified GitHub account. Preserve the existing license. Complete the
repository page and appropriate release, then verify the live page and
installation from a fresh download. Return the actual links and results.
```

To check maintenance without changing public state:

```text
Use github-showcase to check OWNER/REPO for open feedback, pull requests,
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

Use an assistant that can read local files and follow a Skill. The core package is host-independent; documented installation routes and actual client validation are distinguished in the [host guide](skills/github-showcase/references/hosts.md) and [validation record](docs/validation.md). Python 3.9+ is needed only for helper scripts. Publishing and maintenance additionally need an authenticated GitHub tool or CLI with appropriate access.

The skill does not include a model or require a paid model API. Your assistant and optional services have their own costs. The assistant reads the project you select; data handling depends on that host and its connected services, so this is not an all-offline guarantee. Exclude credentials and private user data from publishable content.

Static checks cannot prove product functionality, factual accuracy or good design. Maintenance runs when invoked; no background monitor, scheduled model usage or automatic replies are enabled by installation.

## Help, updates and contribution

[Report a problem or suggest an improvement](https://github.com/bingomu/github-showcase/issues) with your Skill version, assistant, steps and a sanitized example. Use the [private security channel](SECURITY.md) for vulnerabilities. Independently maintained; no response-time commitment.

Before updating, back up your installed folder and compare any custom changes. Install the new version to a separate location first. To uninstall, remove only the verified `github-showcase` Skill folder; generated project files remain in their own projects. See [usage and maintenance](docs/usage.md), [contributing](CONTRIBUTING.md), [validation](docs/validation.md), [changelog](CHANGELOG.md) and [sources](skills/github-showcase/references/sources.md).

[MIT License](LICENSE). Preview artwork is original. External projects are references, not endorsements.

© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
