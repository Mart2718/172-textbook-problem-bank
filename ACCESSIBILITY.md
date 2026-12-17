# Accessibility (WCAG 2.1 AA)

Every page built from this bank targets **WCAG 2.1 Level AA**, the standard in the DOJ ADA Title II web rule and the standard LibreTexts uses.

## Built into the generators (applies to every page automatically)

| Area | What the build does | WCAG |
|---|---|---|
| Alt text | Every graph lists its vertices, endpoints, domain, grid spacing and axis ranges: what a sighted student sees, never a computed answer | 1.1.1 |
| Graph contrast | Line #1f4fbf on white is 7.17:1; grid #767676 is 4.5:1 (it stays above 3:1 after PNG anti-aliasing); labels are black | 1.4.11 |
| Graph data table | Every graph has a collapsed table of values (every 0.5 unit) with a caption and `th scope="col"`, the same data as the image | 1.1.1, 1.3.1 |
| Graph legibility | 10–12 pt labels, 200 dpi, shown up to 480 px wide (SVG copies are kept too) | Recommended |
| Math | MathJax `\( \)`, rendered and spoken by LibreTexts, not images of math | 1.1.1, 1.3.1 |
| Structure | LibreTexts exercise template: `box-exercise` sections, real lists for parts, `<dl>` answers | 1.3.1 |
| Valid markup | Block content is never placed inside `<p>`; `<` and `>` inside math are written `\\lt` and `\\gt` so no bare `<` reaches the editor; nesting is checked | 4.1.1 |
| Unique labels | Data-table toggles and captions name their exercise ("… (Exercise 3)") | Recommended (2.4.6) |
| Mappings | Alt text lists every input, every output and every arrow | 1.1.1 |
| Tables of points | Rows follow the graph in trace order, not sorted, so the table never does the vertical line test for the student | 1.1.1 (equal access) |
| Self-check marks | ✓ / ? / ✗ always appear with their words ("got it," "unsure," "not yet"); the "After You Finish" steps are a real list | 1.1.1, 1.3.1 |
| Color | Nothing is conveyed by color alone (the student-work box has a text label) | 1.4.1 |
| Text contrast | Student-work box: black on #fbf4ec is 19.25:1 | 1.4.3 |

## Audit log

### FN2 pilot (Nov 17, 2026): first pass plus an independent second pass
- **Fixed:** a `<div>` was inside a `<p>` in the Spot the Slip problem (4.1.1); the gridlines were 1.66:1 and students read values against them (1.4.11, potential failure); the graph labels were small (recommended practice); the alt text now includes grid spacing and axis ranges.
- **Passed:** text contrast, answer leakage in alt text (both passes: the alt text gives only what's visible, never interpolated values), link text, reading order.
- **Needs testing in LibreTexts with a keyboard and a screen reader:** the Answer toggles (keyboard, focus, expanded state); MathJax speech for piecewise `cases`; whether lettered sub-parts are announced as "a, b" or "1, 2"; reflow at 320 px and 400% zoom; whether images load from GitHub.
- **Equal access (resolved after the ChatGPT audit):** screen-reader students had to work out values between vertices. Every graph now gets a half-unit **table of values** in a collapsed toggle, built from the same data as the graph.

---
This is an AI-assisted code-level review, not a compliance certification and not equivalent to testing with real assistive technology. Final acceptance goes through the institution's designated accessibility review and approval process.

### FN1 (Nov 17, 2026): first pass plus an independent second pass
- **Confirmed failures:** none.
- **Fixed (potential failures and recommended practice):**
  - A bare `<` in math became `\lt`. This was applied at render time, so FN2 benefits too without unlocking it.
  - The grid was darkened to #767676: the PNG anti-aliasing had lowered #949494 to 2.46:1.
  - Toggle and caption labels now name their exercise.
  - Tables of points follow the graph in trace order.
  - Alt text now says when a curve continues past the window.
  - Piecewise segments have closed dots at their outer ends.
  - Alt text no longer repeats the "Graph A" label.
- **Still needs testing in LibreTexts:** keyboard and screen-reader operation of the toggles; MathJax speech.

### Section 1.2 page (FN2 + FN3), Dec 11, 2026: first pass plus an independent second pass
- **Confirmed failures:** none.
- **Fixed:**
  - **Arrow ends:** the alt text now gives where each arrowhead is and which way it points. Before, it said the graph went "past the edge of the window," which didn't match the picture.
  - **Sketch example graphs:** no longer point to a table that doesn't exist.
  - **Open-dot table rows:** now say "(open dot)", the same as the picture, without explaining what an open dot means.
  - **Sketch problems:** students may describe their graph as an ordered list of points, an alternative to drawing.
  - **Location words:** "shown below" became "the example graph follows."
  - **Markup:** a criteria list inside `<p>` (4.1.1) is now fixed for every block element.
- **Section pages:** multi-outcome pages tag each exercise with its outcome in the legend, list every objective, and link every CheckIt bank.
- **Still needs live testing:** the toggles, MathJax speech, and how the lower-alpha lists are read aloud.

### 1.3 LF1 page, Dec 12, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. Contrast computed: blue line #1f4fbf 7.17:1, red dashed line #b3261e 6.54:1, grid #767676 4.54:1 on white.
- **Two lines on one graph (Ex 7):** told apart by color, by solid vs. dashed, and by a text label on each line (1.4.1). Alt text gives each line's style and its marked points; it never states a slope, steepness or direction (the questions ask for those).
- **Line graph with no marked points (Ex 4a, CheckIt style):** alt text says so; the grid points the line passes through are in a collapsed table (equal access).
- **Fixed (shared build, every page):** empty `<p></p>` after an exercise legend is no longer written; part lists carry `type="a"` as well as the CSS, so screen readers say letters. **Fixed (LF1):** the "f" label sits next to its line instead of overlapping a marked point.
- **Kept:** `<h4>`/`<h5>` headings (Dr. Romero's LibreTexts template).
- **Still needs live testing:** the toggles by keyboard, MathJax speech, and sideways scroll of the longest student-work line at 320 px.

### 1.4 LF2 page, Dec 12, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. Contrast: line #1f4fbf 7.17:1, grid #767676 4.54:1 on white; student-work border 3.97:1 on its background.
- **Graph (Ex 2, CheckIt style, no marked points):** alt text gives no slope, intercept or equation; the grid points on the line are in a collapsed table (equal access). The y-intercept falls between grid lines for every student.
- **Fixed:** the prompt now comes *before* the graph (1.3.2; shared build: a single prompt may sit in the stem, and an empty prompt paragraph is not written); alt text says "the table that follows the graph" instead of "below".
- **Still needs live testing:** the toggles by keyboard, MathJax speech, and reflow of the longest answer lines at 320 px.

### 1.4 LF3 page, Dec 14, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. Contrast: blue #1f4fbf 7.17:1, red dashed #b3261e 6.54:1, grid #767676 4.54:1 on white.
- **Question graphs (Ex 10 choices A–D, Ex 11 student's graph):** alt text gives two dotted points and rises/falls, what a sighted student reads, and never which choice is right or what the slip is. **Answer graphs** sit inside the collapsed Answer and carry full descriptions.
- **Graphing for students who cannot draw:** the Remember box allows two points plus direction; the bridge lets students name the region's four corners instead of shading.
- **Fixed:** vertical vs horizontal lines differ by orientation, solid/dashed and text labels (named in the alt); the shaded trapezoid has a dark outline (≥ 3:1); a stray plain-text point in Ex 10's key is now MathJax.
- **Still needs live testing:** toggles by keyboard, MathJax speech, tick-label legibility at 320 px.

### 1.4 LF5 page, Dec 14, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. No images; one data table (caption, `th scope="col"`).
- **Fixed:** a table cell showed the TeX thousands separator literally ("1{,}550"); table cells now use plain "1,550" and the build was checked for any `{,}` outside math (0). The student-work box sets its own text color (#1a1a1a) along with its background, so it keeps its contrast under a dark theme.
- **Still needs live testing:** how screen readers speak `\$1{,}500` in MathJax, reflow of the longest inline expressions at 320 px, and the toggles by keyboard.

### 1.5 PR1 page, Dec 14, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. The vertex is a red **square**, other points are blue dots (red vs blue is only 1.10:1, so shape carries the difference); the axis of symmetry is dashed #333333 (12.63:1).
- **Graphs A–D (question content):** alt text gives direction, the marked turning point and two marked points, what a sighted student reads, never which equation matches. All four now share one window so widths compare honestly.
- **Fixed:** alt text uses exact fractions (−13/4), matching the answer text.
- **Sketching:** the Remember box lets students who cannot draw describe the graph by its direction, vertex and two pairs of mirror-image points.
- **Still needs live testing:** toggles by keyboard, MathJax speech, reflow of the longest lines at 320 px.

### 1.5 PR2 page, Dec 15, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. No images. Student-work box text #1a1a1a on #fbf4ec is 15.96:1; the #b5651d border is decorative (3.97:1).
- **Fill-in table (Exercise 12):** caption names the exercise and says what to fill in; `th scope="col"`; empty cells are announced with their column header.
- **Reflow (1.4.10):** the longest chains (Exercise 9a factoring, Exercise 5) were split into separate math pieces with words between them so they can wrap at 320 px.
- **Still needs live testing:** MathJax speech for dollar amounts with TeX thousands separators, toggles by keyboard, heading outline inside the LibreTexts template.

### 1.6 FN5 page, Dec 15, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. Graph line #1f4fbf is 7.17:1 on white; gridlines 3.36:1; student-work box text 15.96:1.
- **Graphs of p and q (question content):** alt text lists vertices, closed endpoints, domain, grid spacing and axis ranges, nothing a sighted student would have to compute. Half-unit tables below each graph.
- **Fixed (shared build):** the two table toggles had the same name; every graph's toggle now names its function ("Table of values for the graph of p"). All locked outcomes rebuild unchanged in content.
- **Still needs live testing:** reflow of the longest chains (Exercise 2d nested fractions, 10d) at 320 px, toggles by keyboard, MathJax speech.

### 1.7 FN6 page, Dec 17, 2026: first pass plus an independent second pass
- **Confirmed failure, fixed:** raw TeX (`\frac{23}{6}`) appeared in the two graph-value tables. Fixed in the generator: graph vertices are spaced so every half-unit value is a terminating decimal. (The shared table code prints exact fractions as plain text; any future graph must keep half-unit values terminating.)
- **Alt text:** both graphs list vertices, closed endpoints, domain, grid and axis ranges; no "one-to-one" or "increasing" stated. Contrast: line 7.17:1, text in the student-work box 15.96:1.
- **Still needs live testing:** reflow of the longest swap-and-solve chains at 320 px; toggles by keyboard; MathJax speech for \(\sqrt[5]{\ }\).

### 1.8 FN4 page, Dec 17, 2026: first pass plus an independent second pass
- **Confirmed failures:** none. Curve and dots #1f4fbf 7.17:1; gridlines #767676 4.54:1; student-work text about 16:1.
- **Question graphs:** alt text gives shape, closed endpoints, key points and the window, never the transformations; each curve graph has a key-point table (caption, `th scope`). Problem 8's alt text describes "a U-shaped curve" and says both sides leave the grid, so it doesn't name the parent function the student must identify.
- **Answer graphs** sit inside the Answer block with full descriptions; the visible label is no longer repeated inside the alt text.
- **Still needs live testing:** toggles by keyboard (12 "Answer" labels, each inside its own exercise), 320 px reflow, MathJax speech for f(x + 3) versus f(x) + 3.
