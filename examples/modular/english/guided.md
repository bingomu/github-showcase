# GitHub Showcase

Turn your open-source tool into a clear GitHub introduction that helps people understand it and get started.

For authors who have a working project but need help explaining it and choosing what to show.

[Start with a draft](#start-with-a-draft) | [Compact edition](compact.md) | [Install the skill](../../../README.md#install)

## From a working tool to a useful introduction

Give the assistant your project and existing assets. Get a README draft that explains the purpose, shows the result and guides the first use.

34 modules and 12 suggested compositions help cover setup, costs, permissions and support. No template form or JSON to fill in.

## See what you can get

- [Compact edition](compact.md): the same facts with fewer sections.
- [Fictional sponsor demo, in Chinese](../../sponsorship/README.md): optional commercial modules with explicit disclosures.
- [Module catalog, in Chinese](../../../skills/github-showcase/references/module-catalog.md): what each module answers.

These are inspectable examples, not proof of independent user testing.

**Before you start:** use an assistant that can read local files and follow a Skill. See [host-specific installation](../../../skills/github-showcase/references/hosts.md). Python 3.9+ is needed only for optional helpers.

The Skill includes no model and needs no paid API of its own. Your assistant and optional services may cost money. Data handling depends on the host; exclude credentials and private user data.

## Start with a draft

1. Open this repository in your assistant.
2. Send the prompt below.
3. Open `README.draft.md` and check its purpose, first steps and missing evidence.

```text
Read skills/github-showcase/SKILL.md.
Create an English README draft for this project.
Check the real features and choose useful modules.
Use English illustrations; list missing evidence.
Save README.draft.md and keep the original README.
```

Success means a reviewable draft and verification notes. Merge after review; publishing is a separate request. For another tool, give the assistant that project directory and the actual path to this Skill.

## If something gets stuck

- Skill not found: confirm its path and ask the assistant to read `SKILL.md` directly.
- Output already exists: choose a new draft filename.
- Missing screenshot: list the gap; do not invent product evidence.

See [installation and host requirements](../../../skills/github-showcase/references/hosts.md).

## Use it again

Back up the installed Skill, compare local changes and install the new version separately. Existing directories are protected.

Drafts and images remain in their own project. Back them up separately.

Remove only the verified Skill installation. Project outputs are not deleted when the Skill is removed.

**Release and help:** Publishing and on-demand maintenance were added in v0.4.0; see the [changelog](../../../CHANGELOG.md). See [current releases](https://github.com/bingomu/github-showcase/releases) and [report a problem](https://github.com/bingomu/github-showcase/issues). Report vulnerabilities through the [security policy](../../../SECURITY.md). This is a maintained example, not independent user validation. See the [verification record](../../../docs/validation.md).

[MIT License](../../../LICENSE). Copyright 2026. Made by Genzo. [X](https://x.com/robinham) | [GitHub](https://github.com/bingomu)
