# GitHub Showcase

Turn a finished tool into a GitHub project people can understand and start using.

English · [简体中文](README.zh-CN.md)

[Compare complete examples](examples/README.md) · [Explore 12 templates](skills/github-showcase/references/template-catalog.md) · [Get started](#get-started)

![Twelve README structures for products, terminals, libraries, comparisons, workflows, galleries, local tools, research, collections, platforms, minimal tools, and project stories](docs/assets/template-gallery.png)

*Original structure previews, not screenshots of rendered GitHub pages.*

## One project in, a useful introduction out

Provide a project directory, its audience, and any existing screenshots or demos. The skill inspects the evidence, chooses a structure, writes the copy, arranges the media, and checks the local deliverables.

- **12 reading paths.** Applications lead with results, CLIs with commands and output, libraries with a working call, and collections with useful entry points.
- **Separate structure, visual direction, and language.** Use distinct layouts for the same project and maintain separate English and Chinese READMEs.
- **Evidence behind the presentation.** Actual screenshots, valid destinations, supported features, and clear limitations.
- **Optional release materials.** Repository descriptions, suggested topics, social preview plans, release copy, and contribution guidance when needed.
- **Funding and commercial modules.** Voluntary support, sponsor walls, tiers, featured sponsors, banner/text advertisements, affiliate disclosures, and in-kind credits; plus a partnership page and funding-button template. [View the labeled demo](examples/sponsorship/README.md).
- **Respect existing work.** A small edit stays small; hand-written instructions are preserved.

## Compare the same project three ways

| Approach | What readers see first | Full example |
| --- | --- | --- |
| Product | Template choices and visible outcomes | [Product edition](examples/product/README.md) |
| Workflow | A request and the files returned | [Workflow edition](examples/workflow/README.md) |
| Minimal | The shortest useful invocation | [Minimal edition](examples/minimal/README.md) |

The examples use this repository's actual capabilities and files. They are alternative introductions to one project. The examples and authoring references are currently written in Chinese; this README provides the English overview and usage path.

## Get started

Use a skill-compatible assistant with local file access. The workflow below targets Codex; the skill does not provide a model. Python 3.9+ is needed only for optional helper scripts.

**Try without installing:** open this repository in Codex and ask:

```text
Read skills/github-showcase/SKILL.md and use it to prepare a GitHub introduction
for this project. Inspect the actual features and assets, recommend a template,
and deliver a README draft with a media plan.
```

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
| “Write an introduction for this tool” | Template choice, copy, media arrangement, and a local draft |
| “Fix only the installation section” | A scoped correction based on the actual project |
| “Prepare the open-source release materials” | The README and relevant repository or release copy |

## Helper scripts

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

**v0.2.0, local edition**, with funding and commercial modules added. Templates, examples, and helper tools are prepared. The project has not been published to GitHub or evaluated on the user's first real tool yet.

- The checker covers common Markdown/HTML links, image alt text, local paths, and unresolved variables. It is not a complete Markdown parser, does not fetch remote links, and cannot verify product claims.
- PNG previews illustrate structure; they do not establish GitHub rendering compatibility.
- No paid API is required by the skill itself. Assistant subscriptions, optional image generation, and external services have their own costs.
- Publishing, pushing, creating releases, and changing repository settings follow the user's current authorization.
- The package has been prepared and checked for the Codex workflow; other compatible assistants have not been tested.

## Contribute

See [contributing](CONTRIBUTING.md), the [project board](TASKS.md), [validation notes](docs/validation.md), and [sources](skills/github-showcase/references/sources.md). Useful feedback includes a real project, the chosen template, and the step where a reader became confused or could not get started.

[MIT License](LICENSE). Preview artwork is original; external projects are research references only.

© 2026 · Made by Genzo · [X](https://x.com/robinham) · [GitHub](https://github.com/bingomu)
