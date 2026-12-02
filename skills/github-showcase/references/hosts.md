# Supported assistants and workbenches

GitHub Showcase is a portable Agent Skill: `SKILL.md`, relative references, templates and optional Python helpers. Keep the whole folder together. `agents/openai.yaml` is optional Codex UI metadata; other hosts do not need it. No Codex SDK, model API or proprietary tool name is required by the core workflow.

## Choose your entry point

Download the standalone Skill ZIP from the project's Release and extract `github-showcase`, or use the source repository's installer. These are documented loading routes, not a claim that every client has been run in this project. Paths below are user-level; `~` means the home directory on the machine where the assistant runs.

| Assistant | Install or load | Invoke |
| --- | --- | --- |
| Codex | `$CODEX_HOME/skills/github-showcase`, default `~/.codex/skills/github-showcase`; installer `--host codex` | `$github-showcase`, or ask by name |
| Claude Code | `~/.claude/skills/github-showcase`; `--host claude-code` | `/github-showcase`, or ask by name |
| DeepSeek Harness | `$DSH_HOME/skills/github-showcase`, default `~/.dsh/skills/github-showcase`; `--host deepseek-harness` | Ask it to load `github-showcase`; the filesystem skill provider must be enabled |
| Antigravity | `~/.gemini/config/skills/github-showcase`; `--host antigravity` | Ask by name; the App also offers `@` skill selection |
| WorkBuddy | Skills → Add skill → Upload skill; select the standalone Skill ZIP | Enable the imported skill and ask by name |
| ZCode | `~/.zcode/skills/github-showcase`; `--host zcode`; or Settings → Skills → Import an existing installation | `$github-showcase`, or select it in Skills |
| Kimi Code | First existing generic root: `~/.config/agents/skills`, then `~/.agents/skills`; `--host kimi-code` chooses that root and appends `github-showcase` | `/skill:github-showcase`, or ask by name |
| Orca and other third-party workbenches | Install for the assistant running the session, such as Codex or Claude Code, on its actual machine/container | Use that assistant's invocation; verify the skill is visible inside the selected session |

In the source checkout, for example:

```bash
python3 scripts/install_skill.py --host claude-code --dry-run
python3 scripts/install_skill.py --host claude-code
```

The installer copies one selected package and refuses to overwrite an existing directory. `--dest` supplies an exact final directory when using project-level, remote or custom roots. It does not edit host configuration, install agents, import into every installed app, or enable hooks. Kimi's brand-specific skill roots may take priority over the generic root; remove ambiguity by checking which copy the session loaded, without deleting other skills. WorkBuddy's upload route is for its desktop app; do not confuse it with CodeBuddy CLI directories.

Orca is a workbench that runs agents, not a replacement model. Local user-level installation does not automatically install the Skill on an SSH server or in a cloud session. Worktrees can also have different project skill copies. This package does not register a bot, automation or Orca-specific plugin.

## A prompt that works without special syntax

Open your target project and tell the assistant:

```text
Use the github-showcase skill to create an English GitHub README for this project.
Inspect real functionality and existing assets, choose the useful modules,
and save a separate draft. Use English illustrations and captions.
Report what you verified and what still needs evidence.
```

If discovery fails, give the assistant the actual path to the downloaded `github-showcase/SKILL.md`, and ask it to read that file plus referenced resources. This is an explicit file-loading fallback, not proof of automatic discovery. Keep the original repository README until the draft is reviewed.

## Check capabilities before execution

- Authoring requires access to the chosen project and Skill resources. File editing and image viewing depend on the host's tools.
- The optional helpers require Python 3.9+. They use the standard library and do not call a model.
- Publishing and maintenance require an authorized GitHub connector or authenticated CLI; the health helper specifically uses `gh`.
- Actual page verification requires an available browser or preview. If unavailable, report that missing check.
- Skill loading never supplies additional permissions. Follow the user's task scope and the host's controls; do not turn compatibility into automatic installation or publication.

## Documentation checked on 2026-12-01

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [DeepSeek filesystem skill provider](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md)
- [Antigravity skills and surface-specific locations](https://antigravity.google/docs/skills)
- [WorkBuddy desktop skill upload](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)
- [ZCode skill installation and import](https://zcode.z.ai/en/docs/skill)
- [Kimi Code discovery precedence](https://moonshotai.github.io/kimi-cli/en/customization/skills.html)
- [Orca and its underlying agents](https://orca.dev/docs)

Codex's existing installation route is retained and locally exercised. Platform paths and features can change; consult the linked documentation when a host's behavior differs. Documented compatibility, isolated package installation and an actual client task are separate levels of verification.
