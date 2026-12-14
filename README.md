# Blender Reference Fidelity

An Agent Skill for building and reviewing Blender assets against concept art, photos, and design sheets. It asks the agent to inspect each distinct part from multiple angles, fix mismatches, and check the repair before duplicating the part or delivering the asset.

The bay window below shows why this matters. The flat body and curved trim produce the same front silhouette as the reference. The top view and depth measurements reveal the missing curve.

![Front, oblique, and top views of a reference bay window, a flat-body draft, and the rebuilt window](references/bay-window.png)

## Install

Choose **one** install location for the client and scope you want. A personal install is available in all workspaces. A project install is scoped to the project you open.

| Client | Personal location | Project location |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Google Antigravity and `agy` | `~/.gemini/config/skills/` | `.agents/skills/` |

On Windows, `~` is your user folder. Project locations are relative to your project root. Codex and Antigravity can share a single project install.

1. Create the parent directory from the table if needed. Open a terminal in that directory.
2. Clone the repository there.

   ```sh
   git clone https://github.com/NoobSambit/blender-reference-fidelity.git
   ```

   Prefer a download? Use **Code → Download ZIP** on GitHub. Extract it, rename the extracted folder to `blender-reference-fidelity`, then place it in the directory you chose.
3. Check that `SKILL.md` sits directly inside `blender-reference-fidelity/`, next to `references/` and `scripts/`. Open a fresh agent session in your Blender project.

See [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), and [Antigravity skills](https://antigravity.google/docs/skills/) for client-specific discovery settings.

## Use it

Attach the reference images or provide their paths. Include detail sheets, useful alternate angles, and any known dimensions or gameplay constraints. Give the agent access to Blender through its installed executable, Blender MCP, or your existing Blender workflow.

> Use blender-reference-fidelity to build this bay window from the attached sheets. Check the body curve and glazing setback from the top and both oblique views before duplicating it. Fix and recheck anything that differs.

In Codex you can also invoke `$blender-reference-fidelity`. For recurring use, add the following to the project instructions your client reads, such as `AGENTS.md` for Codex and Antigravity or `CLAUDE.md` for Claude Code.

> For Blender asset builds, edits, optimization, and visual reviews, read and apply the installed blender-reference-fidelity skill alongside the project's Blender workflow.

The agent checks visible geometry, joins, proportions, and depth at the part and assembly levels. Independent reviews use visual subagents when the client supports them. Hidden surfaces and views missing from the references are reported as inferred or unverified.

## Optional comparison tools

| Tool | What it produces | Requires |
| --- | --- | --- |
| [inspect_shape.py](scripts/inspect_shape.py) | Five isolated clay views and depth measurements that identify the object hit by each ray | Blender with Cycles. Tested on Blender 5.3.1. |
| [compare.py](scripts/compare.py) | Side-by-side images, overlays, pixel differences, and optional silhouette overlap | Python with Pillow 9.1 or later |

The skill itself needs no Python packages. See the [measurement guide](references/measurements.md) for runnable commands, input requirements, and how to interpret the outputs.

## Update or remove

For a Git install, run `git pull --ff-only` inside the installed `blender-reference-fidelity` directory. For a ZIP install, replace that skill folder with a freshly extracted copy. Open a fresh agent session after updating.

To uninstall, remove that skill folder and any project instruction you added for it.

## Report an issue

Share the agent and Blender versions, the expected shape, and a small set of reference and build crops that reproduce the problem. Include source images or models only when you have permission to share them.
