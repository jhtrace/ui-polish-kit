# UI Polish Kit

[한국어](README.ko.md) · [Skill](skills/ui-polish-kit/SKILL.md) · [Try the example](skills/ui-polish-kit/assets/navigation.html) · [MIT](LICENSE)

An installable skill for **Codex and Claude Code**. Give it one frustrating flow. It can review the screen, implement a targeted change in the existing design system and verify the result on mobile and web.

> “The edit control looks right, but tapping near the edge does nothing. Keep its appearance. Make it easier to hit, then check keyboard access, dark mode and the return path.”

<p>
  <img src="docs/light.png" width="260" alt="Field notes on a light background with All notes selected">
  <img src="docs/dark.png" width="260" alt="The same example in dark mode with Saved selected">
</p>

The sample is a local HTML file with synthetic data. Switch filters quickly, remove the last saved item, press Tab and turn on **Solid bar**. Selection, focus and the empty state are part of the example. It uses CSS and native HTML controls. No account or third-party runtime is required.

## Install

To install for both clients across your projects, use Git and Python 3.10+.

```sh
git clone https://github.com/jhtrace/ui-polish-kit.git
cd ui-polish-kit
python3 install.py --user
```

Alternatively, [download the source ZIP](https://github.com/jhtrace/ui-polish-kit/archive/refs/heads/main.zip), extract it and run the last command from the folder containing `install.py`. For a manual install, copy [skills/ui-polish-kit](skills/ui-polish-kit) as a directory into the project's `.agents/skills/` for Codex or `.claude/skills/` for Claude Code.

For a single project, replace the last command with `python3 install.py --project /path/to/project`. Choose a single client with `--client codex` or `--client claude`. The installer copies the skill without installing dependencies or overwriting existing folders. Personal installs respect `CODEX_HOME` and `CLAUDE_CONFIG_DIR`, falling back to `~/.codex/skills` and `~/.claude/skills`. Start a new session to discover the skill. To upgrade, back up your existing copy and replace just this skill directory.

## Ask for the right level of change

**Codex** — `$ui-polish-kit Review checkout on a small phone. Give me the three highest-impact findings. No edits.`

**Claude Code** — `/ui-polish-kit Fix the sheet's crowded choices. Preserve the design, support large text and test dismissal and focus return.`

**Apple workflow** — `$ui-polish-kit Refine this iPhone filter. Review its structure, then make selection interruptible. Use glass only if it stays readable. Verify both fallbacks.`

**Compare clients** — `$ui-polish-kit Compare Flutter and web for changing a photo. Include a cancelled crop, an old link and saving from a filtered list.`

## What travels with the skill

| Module | Use it for |
|---|---|
| [Foundations](skills/ui-polish-kit/references/foundations.md) | Adapt the host theme, 4/8 spacing, typography, hit regions and contrast |
| [Flows](skills/ui-polish-kit/references/flows.md) | Simplify duplicate paths, improve forms and feedback, preserve state and permissions |
| [Motion](skills/ui-polish-kit/references/motion.md) | Direct manipulation, interruption, release velocity and reduced motion |
| [Apple workflow](skills/ui-polish-kit/references/apple.md) | Combine a design review, interaction review and optional material treatment without skill name conflicts |
| [Verification](skills/ui-polish-kit/references/verification.md) | Test viewport, theme, assistive input and state parity with optional web and Flutter helpers |

The core skill works offline. No API key or app-specific assets are needed. All numbers are starting points unless your project explicitly adopts them. It includes no production deployment workflow.

## Run optional checks

Use an isolated development environment. To try the browser checks, install Python Playwright and the engines you want. Each smoke test starts its own local server, exercises the sample and checks a second fixture with deliberately small targets, low contrast and overflow.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium webkit
python3 tests/browser_smoke.py
python3 tests/browser_smoke.py --engine webkit
```

To measure an existing local page, supply a loaded-state selector. The default matrix uses light and dark at widths 320 and 390. Add `--strict` for a nonzero result when candidates are found. Reports include measurements without the page's text or input values. Review the [limits](skills/ui-polish-kit/references/verification.md) before relying on the results.

```sh
python3 skills/ui-polish-kit/scripts/check_web.py http://localhost:4173 --ready main
```

For the Flutter smoke test, copy [ui_polish.dart](skills/ui-polish-kit/assets/ui_polish.dart) to `test/support/ui_polish.dart` and [flutter_smoke_test.dart](tests/flutter_smoke_test.dart) to `test/` in a scratch Flutter project with `flutter_test`. Run `flutter test test/flutter_smoke_test.dart`. The helper covers compact width, dark theme, large text and reduced-motion landscape.

## Credits

The Apple workflow draws on [Peilin Wu's design skill](https://github.com/dickwu/apple-design-skill), [Emil Kowalski's motion skill](https://github.com/emilkowalski/skills/tree/main/skills/apple-design) and a review of [Armagan Amcalar's WebGL library](https://github.com/dashersw/liquid-glass-js). They are independent, optional projects. The two skills use the same internal name. The kit routes by role and source. It does not redistribute those implementations, Apple's HIG pages or fonts. Additional inspiration includes @leem0gi's UI/UX series, [Apple's HIG](https://developer.apple.com/design/human-interface-guidelines/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/). No affiliation with Apple is implied.
