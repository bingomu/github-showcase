# GitHub Showcase

Turn a finished tool into a GitHub project people can understand and start using.

English · [简体中文](README.zh-CN.md)

[Get started](#get-started) · [Compare complete introductions](examples/modular/README.md) · [Explore 34 modules](skills/github-showcase/references/module-catalog.md)

## One project in, a useful introduction out

Provide a project directory, its audience, and any existing screenshots or demos. The skill inspects the evidence, chooses a structure, writes the copy, arranges the media, and checks the local deliverables.

- **34 modules selected for the project.** Six core information areas, twelve conditional requirements, and sixteen optional modules. Related information can share a section.
- **12 recommended reading paths.** Applications lead with results, CLIs with commands and output, libraries with a working call, and collections with useful entry points. Original full-page templates remain compatible.
- **A clear first task.** Explain where to act, what to choose, what success looks like, and how to recover; cover costs, permissions, updates and removal when relevant.
- **Separate structure, visual direction, and language.** Use distinct layouts for the same project and maintain separate English and Chinese READMEs.
- **Evidence behind the presentation.** Actual screenshots, valid destinations, supported features, and clear limitations.
- **Optional release materials.** Repository descriptions, suggested topics, social preview plans, release copy, and contribution guidance when needed.
- **Funding and commercial modules.** Voluntary support, sponsor walls, tiers, featured sponsors, banner/text advertisements, affiliate disclosures, and in-kind credits; plus a partnership page and funding-button template. [View the labeled demo](examples/sponsorship/README.md).
- **Respect existing work.** A small edit stays small; hand-written instructions are preserved.

## Compare two complete introductions to the same project

| Approach | Reading path | Full example |
| --- | --- | --- |
| Guided | See the outcome, then complete a first task; nine sections | [Guided edition](examples/modular/guided.md) |
| Compact | Read the conditions and start; five combined sections | [Compact edition](examples/modular/compact.md) |

Both use the same project facts and cover fourteen required information areas. Reproducible composition manifests are included; users do not need to write them. The [three original examples](examples/README.md) and [twelve recommended compositions](skills/github-showcase/references/template-catalog.md) remain available.

![Guided and compact opening excerpts using the same facts with different reading orders and combined information](docs/assets/modular-comparison.png)

*Original opening-excerpt illustration, not a GitHub screenshot. The linked Markdown files contain the complete introductions.*

Examples and authoring references are currently written in Chinese. This README provides the English overview and usage path; the assistant can produce either language.

## Get started

Use a skill-compatible assistant with local file access. The workflow below targets Codex; the skill does not provide a model or require a paid API. Assistant subscriptions and optional services have separate costs. Python 3.9+ is needed only for optional helper scripts. The assistant reads the specified project; data handling depends on the host and connected services. Exclude credentials and real user data first.

**Try without installing:** open this repository in Codex and ask:

```text
Read skills/github-showcase/SKILL.md and use it to prepare a GitHub introduction
for this project. Inspect the actual features and assets, select the necessary
modules and layouts, and deliver README.draft.md with a media plan. Preserve
the existing README and report verified facts and outstanding checks.
```

Open the resulting draft: it should explain the purpose, provide a starting path, and state current limits. See [usage and maintenance](examples/modular/usage.md) for troubleshooting, backup, updates and removal.

**Install for Codex:** run from this repository:

```bash
python3 scripts/install_skill.py
```

The installer copies the self-contained skill to `~/.codex/skills/github-showcase` and refuses to overwrite an existing destination. `--dest` selects the final skill directory. Then invoke it in a new Codex session:

```text
Use $github-showcase to prepare English and Chinese READMEs for this tool.
Show two distinct first-screen options using the same assets, and wait for
my choice before completing the full README.
```

The development run did not automatically install the skill globally.

## Ask for the result you need

| Request | Deliverable |
| --- | --- |
| “Audit the README without changing it” | Concrete findings about evidence, structure, links, and media |
| “Write an introduction for this tool” | Module and layout choices, copy, media arrangement, and a local draft |
| “Fix only the installation section” | A scoped correction based on the actual project |
| “Prepare the open-source release materials” | The README and relevant repository or release copy |

## Helper scripts

Check declared module coverage and unresolved conditions:

```bash
python3 skills/github-showcase/scripts/compose_readme.py \
  --manifest examples/modular/guided.plan.json --check
```

Use the same manifest with `--output` to create a new draft. See [composition rules](skills/github-showcase/references/composition.md). Coverage declarations are editorial claims; the tool does not understand or verify their meaning.

Check this repository's README:

```bash
python3 skills/github-showcase/scripts/check_readme.py README.md --root .
```

Fill a template with reviewed Markdown facts:

```bash
python3 skills/github-showcase/scripts/render_template.py \
  skills/github-showcase/assets/templates/11-minimal.md \
  --facts examples/minimal/facts.json \
  --output examples/minimal/README.generated.md
```

Existing output files are protected. The JSON demonstrates mechanical substitution; the assistant normally does the editorial work, so users do not need to write JSON.

## Status and limits

**v0.3.0, local edition**, with a module library, conditional rules, 45 snippet variants, 12 recommended compositions and complete examples. The project has not been published to GitHub or evaluated on the user's first real tool yet.

- The checker covers common Markdown/HTML links, image alt text, local paths, and unresolved variables. It is not a complete Markdown parser, does not fetch remote links, and cannot verify product claims.
- PNG previews illustrate structure; they do not establish GitHub rendering compatibility.
- No paid API is required by the skill itself. Assistant subscriptions, optional image generation, and external services have their own costs.
- Publishing, pushing, creating releases, and changing repository settings follow the user's current authorization.
- The package has been prepared and checked for the Codex workflow; other compatible assistants have not been tested.

## Contribute

See [contributing](CONTRIBUTING.md), the [project board](TASKS.md), [validation notes](docs/validation.md), and [sources](skills/github-showcase/references/sources.md). Useful feedback includes a real project, the chosen modules, and the step where a reader became confused or could not get started.

[MIT License](LICENSE). Preview artwork is original; external projects are research references only.

© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
