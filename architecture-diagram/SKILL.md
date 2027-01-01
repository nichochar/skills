---
name: architecture-diagram
description: "Draws a high-level architecture diagram of a system as a hand-written SVG for a README or docs, with a short written section beside it. A handful of cards in one row, real product logos, a database cylinder for storage, one small illustration of the physical device, and one hand-written annotation on the design choice that matters. It switches between light and dark themes. Use when asked for an architecture diagram, a system diagram, or a picture of how a project fits together. Not for data charts, flowcharts of code logic, sequence diagrams or slide decks."
metadata:
  tags: [Design]
---

# Architecture diagram

Draw the picture a newcomer needs to see how a system fits together, and what they would have to set up to run their own copy. The bar: someone glances at it in a README and can name every part and say what moves between them.

The result is one SVG, written by hand and committed to the repo, plus a short section of prose. The style is high level with a little flair: a few cards, real logos, one illustration, one hand-written note. It is not a map of the code.

`reference/example-inkloop.svg` is a finished diagram in this style. Copy its `<style>` block, markers, card, cylinder, icon tile and annotation markup rather than starting from scratch. `scripts/render.sh` renders a diagram in both themes so you can look at it.

## 1. Read the system first

- Read the README, the docs, the deploy config (for example `wrangler.jsonc`, `docker-compose.yml` or Terraform) and the entry points. List every runtime piece, what calls what, and which outside accounts or devices a user must own.
- Check each claim against the code as it is today. Draw nothing that is not built. If the user wants a planned piece shown, mark it "planned" with a dashed border. Recheck before each commit, because the system may have changed since you started.
- Get the direction of each call right. If only one component calls an outside API, the arrow leaves that component, not its parent.

## 2. Pick the level of abstraction

Your first draft will be too detailed. In the session this skill came from, a first version with numbered steps, secrets lists, folder tables and a legend was rejected as "way too complicated". Start from this budget:

- **Four or five main cards in one left-to-right row**, in the order of the main flow: who starts it, where it runs, where data is stored, where it ends up. Draw one card for each thing the reader must own, set up or recognise: an account, a service, a device. Do not draw one for each module, queue or table.
- **At most two side cards** under the row for outside dependencies, such as a model API, joined to the row by a vertical arrow.
- **Each card:** a title plus two to four short lines (about 20 characters each) on what it does, in plain words. Leave out environment variable names, file paths, table names, scopes and ports.
- **Each arrow:** one or two words, such as "document", "PDF", "ink" or "review".
- **Leave out entirely:** legends, numbered step badges, secrets, setup steps and folder layouts. Arrow colours and labels make a legend unnecessary. Setup details belong in the prose or the setup doc.
- **Zoom into at most one card**, and only when it holds the design decision a reader would ask about. For example, one Worker holds the secrets and the other opens untrusted files. Widen that card and show two sub-boxes inside it, each with a monospace name and up to four short lines. Offer this as a variant for the user to judge rather than doing it unprompted.

## 3. Add the flair

The flair is what makes the diagram feel finished. Add all four kinds, one of each where it fits:

- **Real logos.** For a group of alternatives (Claude Code, Codex, Grok), put each logo in an icon tile: a 40 x 40 box with the soft background colour, corner radius 10, a 24 px logo, and an 11 px caption under it. For a platform (Cloudflare), put the logo beside the card title.
  - Take logo paths from Simple Icons, which is CC0. Pin the version, for example `https://cdn.jsdelivr.net/npm/simple-icons@15.0.0/icons/<slug>.svg`. Inline the `<path>`, fill it with the brand's hex colour, and add the comment `<!-- logo: Simple Icons, CC0 -->`.
  - Fill a black or white logo (OpenAI, X, GitHub) with `var(--fg)` so it inverts in dark mode.
  - If Simple Icons does not have a logo, ask the user for an image, then redraw it from a few primitives. For example, the Grok logo became a circle plus two round-capped lines in the background colour. Do not embed a raster image. Zoom in to check the shape against the user's image.
  - Use logos only to name the product. Never invent a mark you cannot find or were not given.
- **Storage as a database cylinder**, not a card. Draw a body path plus a lid ellipse, and one ridge arc just under the lid (about 22 px below the lid's centre). Centre the logo, title and one muted line vertically between the ridge and the bottom.
- **One illustration of the physical thing** (a tablet, phone, printer or sensor), drawn from primitives in place of a card, with a title and one muted line under it. Use real-world colours that stay the same in both themes. Example: a tablet body in `#2e2e2c`, an e-ink screen in `#f4f3ee`, grey bars for lines of text, and red pen marks (a circled word, a margin squiggle, an underline, a ticked Done box).
- **One hand-written annotation** pointing at the design choice that is not obvious. It says why, not what. Example: "Typst compiled to WASM. Chunky, so it runs in its own Worker (and never sees a secret)".
  - Font: the handwriting stack `"Bradley Hand", "Segoe Print", "Chalkboard SE", "Comic Sans MS", cursive`, at 13.5 px and about 19 px per line. 16 px read as too large.
  - Colour: red pen, `#c4381f` in light mode and `#ff7b63` in dark.
  - At most three lines, in empty space. Point at the target with a curved Bezier arrow ending in an open chevron.
  - Use one annotation per diagram.

## 4. Visual system

Copy these from the reference SVG:

- **Write the SVG by hand.** Do not use Mermaid or an exported canvas. A hand-written file diffs, edits and themes cleanly.
- **Size.** Use a viewBox about 1044 wide and 330 to 360 tall. GitHub displays README images about 900 px wide, so keep text at 11 px or more. Body text is 13 to 14 px; card titles are 18 px at weight 650.
- **Theme.** Define colours as CSS variables on `svg` in a `<style>` block, and define them again under `@media (prefers-color-scheme: dark)`. Add an opaque background `rect` with corner radius 16 so the diagram reads on any page colour.
  | Token | Light | Dark |
  | --- | --- | --- |
  | `--bg` | `#fcfbf8` | `#0d1117` |
  | `--fg` | `#1f2328` | `#e6edf3` |
  | `--muted` | `#59636e` | `#9198a1` |
  | `--card` | `#ffffff` | `#161b22` |
  | `--line` | `#d1d9e0` | `#3d444d` |
  | `--soft` | `#f3f4f6` | `#21262d` |
  | `--doc` (out) | `#0969da` | `#4493f8` |
  | `--ink` (back) | `#cf222e` | `#f85149` |
  | `--rev` (result) | `#1a7f37` | `#3fb950` |
  | `--pen` (annotation) | `#c4381f` | `#ff7b63` |
- **Cards.** Fill with `--card`, stroke 1.25 px in `--line`, corner radius 12. Do not add coloured top borders or accent bars; the user rejected them. Sub-boxes use the `--soft` fill with no stroke.
- **Arrows.** Stroke 2.5 px with round caps and filled triangle markers (`markerUnits="userSpaceOnUse"`, `orient="auto-start-reverse"`).
  - Colour carries the meaning: blue for what goes out, red for what comes back, green for the result the user gets.
  - Draw each pair as outbound on top (y about 100) and return underneath (y about 140). Put the top label above its arrow and the bottom label below its arrow, centred in the gap.
  - A link inside a card is a small grey double-headed arrow.
- **Type.** Use the system sans stack, and monospace only for component names such as `inkloop-hub`.
- **Accessibility.** Add `role="img"`, a `<title>`, and a `<desc>` that describes the whole flow in sentences.

## 5. Check by rendering

Run `scripts/render.sh <diagram.svg> <outdir>`. It writes `light.png` and `dark.png` at 1.5x through headless Chrome; open both images.

Look for:

- text running past the edge of its card
- labels colliding with arrows
- captions running together
- uneven gaps
- anything hard to read in dark mode

For small detail such as logos, render at scale 4 and crop, for example with `sips -c <h> <w> --cropOffset <y> <x>`. Fix and render again until it is clean. Never call the diagram done before looking at both renders. If there is no Chrome, say so and ask how to check it.

## 6. Iterate with the user

- After every change, show the light render in chat, and the dark one when colours changed.
- When the user asks to "try a variation", write it to a separate file in a scratch folder and show it. Keep the committed version until they choose.
- Expect feedback on size and alignment, and change things in small steps.

## 7. Write the prose

Keep the README section short:

1. A heading.
2. The image, with alt text that describes the whole flow, for example `![<project> architecture: ...](docs/media/architecture.svg)`.
3. One bullet per card: the name in bold, then one or two sentences. For the zoomed card, include the reason for the split.
4. "To run your own copy you need:" followed by three to five bullets naming accounts and hardware.
5. One line naming what is optional, with a link to the setup doc.

Details such as environment variables, scopes and tables go in the setup doc, not here. Save the SVG where the repo keeps media; use `docs/media/architecture.svg` when there is no convention. Commit only when the user asks, following the repo's commit rules.

## Checks before handing over

- Five main cards or fewer, at most four short lines each, and no config names inside cards.
- Every card and arrow is true of the code today.
- At most one zoomed card, one illustration and one annotation.
- Logos come from Simple Icons, or are redrawn from an image the user gave, with the source in a comment.
- Both themes rendered and viewed.
- `<title>`, `<desc>` and README alt text describe the whole flow.
