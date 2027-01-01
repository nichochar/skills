---
name: isometric-explainer
description: "Explains how a machine, device or physical mechanism works as an interactive web page of hand-inked isometric figures with working buttons (power, cutaway, labels, modes) and a short caption that changes with the state. Use when asked to show, illustrate or explain how a physical thing works (a humidifier, a kettle, a lock, a piezo crystal, a camera shutter) or for a \"Colorfigures-style\" figure. Not for data charts, software architecture diagrams, flowcharts or static illustrations."
metadata:
  tags: [Design]
---

# Isometric explainer

Turn "how does this thing work?" into a page of one to three playable figures. Each figure is a hand-inked isometric drawing on a flat colour plate. Next to it sit a heading, a caption that changes with the figure's state, and a row of buttons. The bar: someone presses every button once and can then explain the mechanism in their own words.

`reference/example-humidifier.html` is a finished page in this style: an ultrasonic humidifier (Fig. 01) and the piezoelectric disc that drives it (Fig. 02). Copy its structure, helpers and styles. Don't start from scratch. `scripts/screenshot.py` clicks buttons and screenshots the page so you can check it.

The style is inspired by Colorfigures ([colorfigures.vercel.app](http://colorfigures.vercel.app)), a hand-inked isometric figure collection.

## 1. Get the physics right first

- Work out the real mechanism before drawing anything. Read up if you are not sure. Name the energy flow: what goes in, what moves or changes, what comes out.
- Pick one to three figures. The first figure is the whole device. Each later figure zooms into the one part that does the interesting work (for example humidifier → piezo disc → crystal cell). Don't add more than three.
- For each figure, list:
  - **States** the user can switch between (off/on, modes, + / − / AC, tap vs distilled water). Each state needs a caption of two to four sentences saying what is happening and why.
  - **Parts to label.** Use five to seven labels, each at most two short lines.
  - **The one hidden thing** that the cutaway reveals.
- If you simplify reality (for example parts placed differently from a real unit), say so in one line when you deliver the page.

## 2. Page structure

- A header: a title phrased as the question answered ("How your humidifier makes mist without boiling"), plus one muted line.
- One `<section class="fig">` per figure: a two-column grid (figure 1.5fr, text 1fr) that stacks under 820 px. The text column holds a "Fig. 0N" label, an h2, the caption `<p class="say">` and the `.ctl` button row.
- Optionally, a muted `.note` line under the buttons, for example a live counter or a scale disclaimer ("Shown about a million times slower and thousands of times bigger").
- A footer crediting the style.

## 3. Drawing system

- **Inline SVG re-rendered from state.** Each figure is one `<svg>` with a viewBox of about 520 × 440–470. A `draw()` function builds the markup as a string from the state object and sets `innerHTML`. Throttle the animation loop to about 30 fps. Pause figures that are off screen with an IntersectionObserver.
- **Hand-inked look.** Define this filter once in a hidden `<svg>` and put each figure's line art in `<g filter="url(#ink)" stroke="#16181b" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">`:
`feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2"` feeding `feDisplacementMap scale="2.4"`.
Keep labels and particles outside the filtered group so they stay crisp.
Set the stroke on the group, not in CSS, so a child can opt out with `stroke="none"`.
- **Isometric geometry.** Use the helpers from the example. Don't hand-place coordinates.
  - Boxes: `iso(x,y,z) = [ox + (x−y)·0.866, oy + (x+y)·0.5 − z]`. Draw only the three visible faces (the y-max face, the x-max face and the top), using a light, mid and dark tint of the same colour.
  - Cylinders: `cyl(cx, cyBottom, rx, ry, h, fill)` with `ry ≈ 0.58·rx`. That is a side path plus a top ellipse. Stack them for bodies, tanks and nozzles.
  - Draw back to front: shadow ellipse, back parts, body, inner parts, then the front outline again over any translucent body.
- **Cutaway.** Switch the outer shell's fill to translucent (`rgba(255,255,255,.55)` or a tinted equivalent), draw the inner parts, then redraw the shell's front edges with `fill="none"`. Turning labels on also turns the cutaway on, because the labels point at inner parts.
- **Motion that explains.** Animate only what carries the mechanism:
  - vibration: 1–2 px jitter
  - waves: expanding or rising ellipses that fade
  - flow: a dashed path with a moving `stroke-dashoffset`
  - particles: an array of `{x, y, vx, vy, r, life}` that drift and fade
  - deformation: dimensions eased toward a target value

  Ease every changing value (`v += (target − v)·0.15`) so changing state never snaps.
- **Zoom-in.** Show a microscopic view (a crystal cell or a valve seat) as a white circle with a dashed leader line from the part, drawn inside the same SVG.
- **Colour.**
  - One flat plate colour per figure, in light tones that ink reads on. The example uses butter `#f6e3a1` and peach `#f9c9b2`.
  - Real-world colours for materials: water `#7cc4e8` / `rgba(80,165,220,.5)`, ceramic `#d8d2c4`, metal `#c9ced6`, copper wire `#c8692a`.
  - One accent, coral `#ff5a3c`, only for "live" things: an on-state button, field arrows, polarity signs, sparks, a moving duct.
  - The plates stay the same in dark mode. Only the page around them changes, through `light-dark()` tokens.
- **Labels.** Use the `lab()` helper. It draws a dot on the part, a thin leader line, and handwritten text (Kalam 15 px). The text has a `paint-order: stroke` halo in the plate colour. Put labels in the side margins (start-anchored on the right, end-anchored on the left) or above or below with middle anchoring. Leaders must not cross the main body where you can avoid it.
- **Type.** Kalam 700 for the h1 and h2, Instrument Sans for body text and buttons, loaded from Google Fonts.

## 4. Controls

- Use pill buttons 44 px tall with `aria-pressed` reflecting state; a pressed button is filled with the ink colour.
- Use toggles for independent things (power, cutaway, labels, a material switch).
- Use a radio-style group (`data-m`) for mutually exclusive modes.
- Every button changes the drawing visibly within a second, and updates the caption.
- Add a small reset action whenever state accumulates (for example "Wipe the shelf" for mineral dust).
- A toggle's label says what pressing it will do ("Use tap water" ↔ "Use distilled water").

## 5. Check by rendering

Run `python3 scripts/screenshot.py page.html out.png '#btn1' '#btn2' …` with the "most things on" combination: power on, labels on, a non-default mode. Open the PNG and look for:

- labels running off the viewBox or colliding with each other
- parts drawn in the wrong order (front hidden behind back)
- motion too small to notice
- any reported page errors

Fix and re-render. Also check the JavaScript syntax (`node --check` on the extracted script). If no headless browser is available, say so and ask the user to check the page.

## 6. Deliver

- If the client can publish a hosted page or artifact, publish the self-contained HTML. Otherwise send the `.html` file.
- Reply with one or two sentences per figure saying what each button shows. Name any simplifications of reality in one line.
- To add a figure later, add a section and a state/draw pair; leave the existing figures unchanged.

## Checks before handing over

- The physics in every caption is correct. Nothing drawn contradicts how the real device works, except the simplifications you named.
- Each figure has one to three states, a cutaway or zoom-in, and five to seven labels.
- Every button changes the picture and the caption.
- The page renders with no errors, and labels fit in a 360 px-wide phone view (the SVG scales down, so check that the text stays readable).
- No logos, brand marks or copyrighted characters appear. Draw generic devices.
