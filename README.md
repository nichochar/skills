# skills

My personal collection of [Claude skills](https://docs.claude.com) — reusable bundles of instructions that teach a workflow once so it runs consistently every time.

Each skill is a top-level folder with a `SKILL.md` (YAML frontmatter + Markdown instructions, plus optional `scripts/`, `references/`, `assets/`). One flat list, no nesting.

## Skills

- **bro** — restates the previous message in plain human language, no jargon. Invoke with `/bro`; it never fires on its own.
- **build-a-brand** — takes a product from no brand to a live one in five phases: explore many directions, zoom in on the favorites, decide and polish, present it like a design studio, then put it in the code.
- **create-canvas** — Build a freeform canvas to explore, compare, and iterate on ideas. Credit: [Julien Thibeaut / ibelick/skills](https://github.com/ibelick/skills/tree/main/skills/create-canvas) (MIT).
- **explain-diff** — turns a diff, branch, or PR into a self-contained HTML explainer with background, intuition, a code walkthrough, and an interactive quiz.
- **extract-taste** — Turn a site, image, video or app into a canvas of its taste: palette, fonts, type scale and key elements, rebuilt in real code. Credit: [Julien Thibeaut / ibelick/skills](https://github.com/ibelick/skills/tree/main/skills/extract-taste) (MIT).
- **grill-me** — grills you in rounds of numbered questions (each with a recommended answer) until it has a strong shared understanding of a project or task. Triggers on `/grill`, `/grill-me`, or similar.
- **socratic-tutor** — turns an LLM into a strict personal tutor that teaches a topic of your choice using the Socratic method: a diagnostic, a skill map with levels 0-5, one question at a time, spaced review, and a final assessment. Credit: [Jane Street / janestreet/agent_skills](https://github.com/janestreet/agent_skills) (MIT).
- **i-have-adhd** — shapes every reply for an ADHD reader: concrete next action first, numbered steps, no tangents, real time estimates.
- **kindle-highlights** — imports Kindle clippings into SQLite for searching, flashcards, and offline study sites, with English and French header support.
- **stageshow** — builds faux product UI that looks like a real product, as a still illustration or an animated demo with a cursor. Browser and app windows, dashboards, phones, notifications, terminals, bento grids and cursor walkthroughs. Credit: [Benji Taylor / benjitaylor/skills](https://github.com/benjitaylor/skills) (MIT).
- **technical-writing** — layered technical-writing standard (Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax) for docs, RFCs, READMEs, PR descriptions, and commit messages. Invoke with `/technical-writing`; it never fires on its own. Credit: [cursor/plugins (pstack)](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md).
- **writing-review** — critiques essays and blog posts structure-first (one point, lead, mechanism, missing objection, ending), then evidence, voice, and lines; always ends with a ship / one-pass-away / rework verdict.
- **animate** — builds an animation from scratch, deciding in order whether it should animate, its purpose, tool, properties, curve and duration, interruptions and exit. Credit: [Emil Kowalski / emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/animate).
- **architecture-diagram** — draws a high-level architecture diagram of a system as a hand-written SVG for a README or docs, with a short written section beside it, in light and dark themes.
- **domain-naming** — finds an available .com for a new business, product or project, on two tracks (exact-match search phrases and brandable names), checked against Vercel's registrar. Credit: Sean ([seanmor5's gist](https://gist.github.com/seanmor5/9ddcf55037f4bda2f3ccd0b805878ecd)).
- **isometric-explainer** — explains how a machine, device or physical mechanism works as an interactive web page of hand-inked isometric figures with working buttons and a caption that changes with the state.
- **nano-banana-parallax** — builds scroll-driven 4K multi-plane 2.5D parallax storytelling websites using Gemini Nano Banana's native transparency and Playwright contrast QA. Credit: [Google Gemini / google-gemini/demolab](https://github.com/google-gemini/demolab/tree/main/skills/nano-banana-parallax) (Apache-2.0).
- **pm-doc-adversarial-review** — pressure-tests a PM doc (problem statement, one-pager, PRD, strategy, proposal) on both the thinking and the writing, returning ranked findings, hard questions and a verdict, without rewriting it.
- **ultra-adversarial-writing-review** — swarm-reviews a draft or outline with about 20 adversarial subagent critics in two voting rounds, then rewrites it with the winning suggestions.

## Installing

This repo is just source-of-truth; the tools don't scan it. Run `./install.sh` to copy every skill into both Claude Code (`~/.claude/skills/`) and Codex (`~/.codex/skills/`), then restart your session. The script overwrites same-named skills in those dirs, so keep this repo authoritative.

## Attribution

Some skills in this collection are adapted from or inspired by other sources:

- **socratic-tutor** — from [janestreet/agent_skills](https://github.com/janestreet/agent_skills), Copyright (c) 2026 Jane Street Group, LLC, MIT License
- **stageshow** — from [benjitaylor/skills](https://github.com/benjitaylor/skills), MIT License
- **technical-writing** — from [cursor/plugins (pstack)](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md)
- **extract-taste** — from [ibelick/skills](https://github.com/ibelick/skills/tree/main/skills/extract-taste), Copyright (c) 2026 Julien Thibeaut, MIT License
- **animate** — from [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/animate), Emil Kowalski
- **nano-banana-parallax** — from [google-gemini/demolab](https://github.com/google-gemini/demolab/tree/main/skills/nano-banana-parallax), Google Gemini team, Apache-2.0 License
- **domain-naming** — adapted from [seanmor5's gist](https://gist.github.com/seanmor5/9ddcf55037f4bda2f3ccd0b805878ecd), Sean
- **create-canvas** — from [ibelick/skills](https://github.com/ibelick/skills/tree/main/skills/create-canvas), Copyright (c) 2026 Julien Thibeaut, MIT License

## Adding a new skill

1. `mkdir <skill-name>`, then write `<skill-name>/SKILL.md`.
2. The `description` field is the trigger — it's the only part always in context, so be specific about the phrases and contexts that should fire it. Write instructions in the imperative; explain the *why*.
3. Add a one-line entry to **Skills** above, run `./install.sh`, and commit.
