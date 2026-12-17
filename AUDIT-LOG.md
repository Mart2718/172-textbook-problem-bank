# Math Content Audit Log

Process: [`AUDIT-PROMPT.md`](AUDIT-PROMPT.md). The reviewer solves blind, then compares against the key and [`CONVENTIONS.md`](CONVENTIONS.md).
A problem is set to `audited` (and locked) only after **both** reviewers pass it: the in-house agent and ChatGPT.

| Outcome | In-house agent | ChatGPT | Status |
|---|---|---|---|
| FN3 | ✅ Dec 11, 2026: 7 ✅ / 3 ⚠️ / 0 ❌, ⚠️ fixed | ✅ Dec 11, 2026 (whole-page review): 0 math errors; 12 findings, 11 fixed, 1 optional kept | **Audited · locked** |
| FN1 | ✅ Nov 17, 2026: 8 ✅ / 2 ⚠️ / 0 ❌, ⚠️ fixed | ✅ Nov 17, 2026: 6 ✅ / 4 ⚠️ (wording) / 0 ❌, ⚠️ fixed | **Audited · locked** |
| FN2 | ✅ Nov 17, 2026: 9 ✅ / 1 ⚠️ / 0 ❌, ⚠️ fixed | ✅ Nov 17, 2026: 7 ✅ / 3 ⚠️ (access) / 0 ❌, ⚠️ fixed | **Audited · locked** |

## FN2: in-house audit (Nov 17, 2026)

**Blind solve:** matched the key on all 10 problems, every part.

**Fixed after the audit:**
- **Problem 10 (bridge):** the calculus note said the difference quotient was the "slope of the tangent line." It is the slope of a **secant** line, and its *limit* is the tangent slope. The note, part (c) wording and key are corrected, and the key now gives numeric points, (3, 15) and (3 + h, h² + 8h + 15).
- **Function named *h*:** used in Problems 3, 5 and 7 while Problem 10 uses *h* as the increment. *h* is now never a function name (shown as *p*); CONVENTIONS.md updated.
- **Problem 9b:** the check now verifies both solutions.

**Noted, no change:**
- Interpolating between vertices is more work for screen-reader students than for sighted students (also in ACCESSIBILITY.md). One option: give segment slopes in the alt text.
- "…or explain why it is undefined" on every part of Problem 6 hints that one part is undefined. That's acceptable scaffolding.
- Problems 1 and 3 both test the boundary value, deliberately on opposite sides.

## FN2: ChatGPT audit (Nov 17, 2026)

**Result:** all 10 answer keys mathematically correct; the graph images match their descriptions. 7 ✅ / 3 ⚠️ / 0 ❌.

**⚠️ Problems 2, 4, 8 (access):** students using the description had to work out values between the vertices that sighted students read straight off the graph. **Fixed:** each graph now has a **table of values at every 0.5 unit** in a collapsed toggle below it (a real `<table>` with a caption and column headers). The alt text says the table is there. The build verified that each table reproduces the key's answers. No answer-key changes.

**Status:** all 10 FN2 problems set to `audited` and locked in `bank/ch1/FN2.lock.json`. The lock was tested: a changed seed stops the build.

## FN1: in-house audit (Nov 17, 2026)

**Blind solve:** matched the key on all 10 problems, every part. The graphs, alt text and tables agree.

**Fixed after the audit:**
- **Problems 2 and 10:** paired answers are now smallest first ("y = −2 or y = 2"), per CONVENTIONS.md.
- **Problem 7c:** uses the course wording, "f(1) is undefined: 1 is not in the domain …".
- **Problem 10b:** the answer now leads with the top half, which is what the question asks.

**Noted, no change:**
- **Domain (Problems 7–8):** the reviewer noted it goes beyond CheckIt FN1 (the FAQ also calls it an extension). It stays because Midterm 1B assesses it under FN1.
- **Problem 6c** (an output with no arrow is not in the range) is an intentional trap, and the key says so.

## FN1: ChatGPT audit (Nov 17, 2026)

**Result:** all 10 answer keys mathematically correct, and all 8 images match their descriptions. 6 ✅ / 4 ⚠️ / 0 ❌.

**Fixed (wording; no answers changed):**
- **Problems 3–4:** the vertical line test now uses **"intersects"**, so isolated points and closed endpoints count. Table labels now say **"Selected points on Graph …"** for continuous graphs (a sample can show a failure but not prove a pass) and **"All plotted points on Graph …"** for point graphs.
- **Problem 6:** the right oval of a mapping is labeled **"Target values"**, and the key says the unused value "has no incoming arrow, so it is not an output."
- **Problem 10:** the calculus note now reads "Writing the circle as upper and lower functions lets us use single-variable integration to find the area between them."
- **Domain (Problems 7–8):** kept, at Dr. Romero's direction. The page now says "Also practiced in this section: finding the domain of a function with a square root (assessed under FN1 on Midterm 1)."
- **CONVENTIONS.md:** added set notation for finite domains and ranges, "intersects," "target values," and the selected/all-points table labels.

**Bridge (FN1-B-01):** approved by Dr. Romero. **Status:** all 10 set to `audited` and locked in `bank/ch1/FN1.lock.json`.

## FN3: in-house audit (Dec 11, 2026)

**Blind solve:** matched the key on all 10 problems, every part, including the subtle cases: the corner at (−3, 1) is not a turning point; an open end strictly above every included height means no global max; the open dot (−7, 0) is not an x-intercept, but height 0 is still in the range. Images, alt text and tables agree.

**Fixed after the audit:**
- **Spot the Slip:** the stem said the student listed "the local and global extrema" while omitting the global minimum, which could count as a second slip. It now says "the local extrema and the global maximum," so there is exactly one error.
- **Word-description problem:** added "Its graph is one unbroken curve"; "lowest point" became "turning point" so the stem doesn't give away the global minimum.
- **Bridge:** now says **secant** slopes; the claim about the whole line is tied to the vertex, since four secant slopes alone can't show it; the calculus note distinguishes secant slopes from the tangent slope (derivative).
- **Wording:** the occurs-at-vs-value problem asks the comparison first (no giveaway); every interval question says "open intervals of x-values"; the sketch check line adds "or cross the x-axis."

**Noted, no change:** the sketch criteria imply a hidden constraint (for example, no extra x-intercepts), which the key's check line now names.

## FN3: ChatGPT whole-page review (Dec 11, 2026)

**Result:** all 10 exercises, all 8 figures and all 90 table rows checked; every keyed answer correct. 12 findings: 4 math wording, 5 instructions, 1 formatting, 2 accessibility.

**Fixed:**
- **Sketch keys (Ex 1, 3):** they no longer claim every valid sketch *must* be monotone elsewhere; the extra monotonicity is described as a feature of the sample.
- **Written alternative to sketching:** students also say how consecutive points are connected.
- **Tables at open dots:** the value is **undefined**, with the marker noted, e.g. "undefined (open dot at (−7, 0))".
- **New "Remember" note box** before the exercises: local extrema are strict and two-sided; endpoints and flat stretches are never local extrema; a filled endpoint can be global; open intervals for increasing, decreasing and constant.
- **Corner (Ex 6c):** the answer explains with nearby values (lower on one side, higher on the other) instead of a general rule.
- **Ex 6d:** asks for the extrema as points.
- **Ex 7a–b, 8b:** say "in interval notation".
- **Arrows (Ex 7c):** the answer states what each arrow does (one goes down without bound, the other up), not "passes every height".
- **Slip key (Ex 9b):** "global maximum value 7, attained at x = 1" (value vs. point).
- **Bridge (Ex 10c):** the minimum is justified by the vertex, (x − 1)² ≥ 0, not by the sampled secant slopes.
- **Footer (all pages):** "For each ✗ not yet or ? unsure" pairs each symbol with its words.

**Kept (optional):** Ex 5's order. ChatGPT suggested asking location and value first; the in-house audit had asked for the comparison first, to avoid a giveaway.

**Status:** all 10 FN3 problems set to `audited` and locked in `bank/ch1/FN3.lock.json`.

## FN3 Exercise 1: redesigned for first-time learners (Dec 11, 2026)

**Why:** the original sketch had two local maxima at the same height, so the global maximum occurred at both of them. That's correct, but a hard first example. At Dr. Romero's request, Exercise 1 now separates the ideas: the **global maximum is at a filled endpoint** (3, 5), clearly above the one **local maximum** (−1, 3) (template option `global_at_endpoint`; Exercise 3 unchanged).
- **New criterion:** "the global maximum value of f is 5, and it occurs only at x = 3" uses the textbook's value-vs-occurs-at language, and "only" prevents a tie at the other endpoint.
- **New part (b):** explain why (3, 5) gives the global maximum but isn't a local maximum, and why (−1, 3) is a local maximum but not the global maximum.
- The key models labeling the example graph.

**Re-audit (in-house, blind then key):** criteria consistent; the reviewer's own graph and the key's example both meet every criterion; part (b) correct under the strict two-sided convention. Its wording notes (value vs. occurs at; model the labels) were applied. **Relocked.**

## LF1 (section 1.3): in-house audit, Dec 12, 2026

**Sources:** TBIL CheckIt LF1 generator (three function types for average rate of change; slopes from a graph, a table and two points), Dr. Romero's LF1 textbook section and FAQ repo (172LF1), CheckIt support materials (LF1_audit.md), Quiz 2 and Midterm 1 item types (blueprint LF1.a–c). New item types LF1.d–g added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (polynomial, square root and rational average rates; slope three ways), Putting It Together 6 (quadratic on two intervals; 0 rate on a non-flat interval from a graph; steepness vs. sign with two lines; which table could be linear; rain-barrel context with units; zero vs. undefined slope), Spot the Slip 1 (−3² vs. (−3)² at a negative endpoint), Looking Ahead 1 **proposed** (average velocity on [1, 1 + h] approaching the instantaneous velocity).

**Generator checks:** every template computes and asserts its answer; displayed radical forms are rebuilt and compared with the computed value; every search loop fails loudly instead of falling through; all 12 templates pass 39 seeds each. (A `nsimplify` call that approximated radicals was caught by these assertions and replaced.)

**Blind solve (step 1):** all 12 problems solved; image, alt text and tables agree everywhere. **Compare (step 2):** ✅ 10 / ⚠️ 2 / ❌ 0. Fixed:
- **Ex 6(c)** gave away (b) = 0; now "Describe what the graph does between … How does that fit with your answer to part (b)?"
- **Ex 8(c)** said "the linear function"; now "the function you chose in part (b)", and the key notes that a table can fit a line without proving linearity ("could be").
- **Ex 10:** lead-in added; the vertical-line key no longer writes 4/0 as a value.
- **Remember note:** "Give exact answers … unless the problem gives decimals."

**ChatGPT whole-page review (Dec 12):** every keyed answer correct; 6 findings, all fixed:
- **Ex 8(b)** (must fix): the key now checks every pair of consecutive rows, so all four points are shown to fit slope 3/2 (the row at x = 4 was skipped before).
- **Ex 6(c):** the key gives the graph's moves in order ("falls from 4 to 0, and then rises back to 4"), generated from the vertices.
- **Ex 10(c):** no longer states that one slope is 0 and the other undefined; it asks students to classify each line and explain the slope from the coordinates.
- **Remember note / Ex 9:** exact decimals are fine for rates in context; the key shows −1.5 (or −3/2) gallons per minute.
- **Ex 6 table:** "Selected values of g(x) on the graph, every 0.5 unit".
- **How to Use (shared build):** mentions Looking Ahead to Calculus only when an approved bridge is on the page.

**Status:** 11 problems set to `audited` and locked in `bank/ch1/LF1.lock.json`. Bridge LF1-B-01 approved by Dr. Romero (Dec 12) and locked; its in-house blind audit was ✅ (values 16, 24, 30.4, 31.84 → 32 ft/s; calculus connection accurate).

## LF2 (section 1.4): in-house audit, Dec 12, 2026

**Sources:** TBIL CheckIt LF2 generator (standard form; a graphed line; slope and a point; two points), Dr. Romero's LF2 textbook section, the LF2/LF3/LF5 FAQ repo (172LF235FAQ), CheckIt support materials (LF2_audit.md), Quiz 2 and Midterm 1 item types. New item types LF2.c–h added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4, Putting It Together 6 (two point-slope forms → one line; standard form with negative B and a point check; horizontal, vertical and B = 0; same slope through a new point; equation from a table with no x = 0 row; reading point and slope from point-slope form), Spot the Slip 1 (dividing only the x-term by B), Looking Ahead 1 on the page (tangent line and linear approximation).

**Generator checks:** answers computed with exact fractions and asserted (every given point checked on its line; both forms checked equal); the equation formatters were verified against SymPy on 6,000 random lines; all 12 templates pass 39 seeds each.

**Blind solve (step 1):** all 12 solved, no math errors; graph, alt text and table agree. Applied: 7(c) asks for slope and y-intercept "if it has them"; 8(d) accepts "same steepness, never meet"; Ex 4's key notes the other point also works. **Compare (step 2):** ✅ 11 / ⚠️ 1 / ❌ 0. Fixed: the bridge no longer defines a tangent line as "the line that just touches a curve at one point" (false in general); it is the line matching the curve's direction, the limit of secant lines. The key adds that the gap is exactly (x − 2)², and Ex 2's key says a graph-read −1.5 is −3/2. CONVENTIONS gains rows for line equations and standard form.

**ChatGPT whole-page review (Dec 13):** every keyed answer correct; 6 findings, all fixed:
- **Remember box** (must fix): either form is correct *for a nonvertical line*; a vertical line is written x = k; exact fractions apply to the numbers in a line's equation.
- **Ex 12(b):** exact decimals or their fractions (4.4 = 22/5, 4.41 = 441/100) are both accepted.
- **Ex 6(b):** "State the slope and the y-intercept. Give the y-intercept as a point." (matches Ex 1).
- **Ex 7(c):** "B = 0" (undefined on the page) replaced by "has no y-term".
- **Ex 8(d) key:** intercepts given as points, (0, −1) and (0, 2/5).
- **Ex 12 intro:** "As a second point on the curve approaches (2, 4), the secant line through the two points approaches the tangent line."

**Status:** all 12 problems (bridge included) `audited` and locked in `bank/ch1/LF2.lock.json`.

## LF3 (section 1.4): in-house audit, Dec 14, 2026

**Sources:** TBIL CheckIt LF3 generator (two points / point and intercept / two intercepts; slope with a point or intercept; x = c or y = c; an equation in point-slope, slope-intercept or standard form), Dr. Romero's LF3 textbook section, the LF2/LF3/LF5 FAQ repo, CheckIt support materials (LF3_audit.md), Quiz 2 (1.4.2a, 1.4.2b) and Midterm 1 (9A, 9B) item types. New item types LF3.e–g added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (CheckIt's four tasks), Putting It Together 6 (point and x-intercept → equation and graph; both intercepts → equation and graph; graph a point-slope equation and label two points; vertical and horizontal lines through one point and which is the y-axis; standard form with fractional intercepts; which of four graphs matches a point-slope equation), Spot the Slip 1 (moving up for a negative slope, student's graph shown), Looking Ahead 1 on the page (area under a velocity line is distance: the integral).

**Answer format:** graphing answers give two exact points, the slope and the direction, plus an answer graph (inside the collapsed Answer) with full alt text. 19 figures.

**Generator checks:** every named point asserted on its line; all 12 templates pass 24 seeds each.

**Blind solve (step 1):** all 12 solved; every graph matched its alt text. Applied: 7(a) asks for "the point (x₀, y₀)"; any second point accepted; 9(b) also accepts whole-number points; the bridge gives its axis scale, asks for the endpoints, and lets students name the four corners instead of shading; the Remember box says the −8 to 8 grid fits every exercise except the last, and to use another point if an intercept is off the grid. **Compare (step 2):** ✅ 9 / ⚠️ 3 / ❌ 0, all 14 answer graphs checked. Fixed: Ex 3 answer graphs show two dots each; Ex 9 alt text names the intercepts exactly (with decimals) and (c) suggests checking whole-number points; the bridge now says area = distance *when velocity stays positive* (in general the integral of velocity is displacement), and the graph's scale matches the prompt.

**ChatGPT whole-page review (Dec 14):** every keyed answer correct; 5 findings, all fixed:
- **Review zip** (must fix): answer graphs for multi-part exercises shared one file name inside the ChatGPT zip (the LibreTexts page itself always used distinct image URLs). Shared fix in `packet.py`: part letters in the names (`exercise-03a-answer.png`), and the build now stops if two images in a zip share a name.
- **Remember box / Ex 12(a):** a restricted interval means drawing only that segment; 12(a) lets students name the endpoints and describe the segment.
- **Ex 7(c):** asks students to plot and label the two points; the answer graph labels them with coordinates.
- **Ex 9(b):** "show approximately where it crosses each axis" (allows the whole-number-point method in the key).
- **Ex 11(b):** "a valid second point".

**Status:** all 12 problems (bridge included) `audited` and locked in `bank/ch1/LF3.lock.json`.

## LF5 (section 1.4): in-house audit, Dec 14, 2026

**Sources:** TBIL CheckIt LF5 generator (cost, population with calendar years, phone plan, rice, leaky container), Dr. Romero's LF5 textbook section, the LF2/LF3/LF5 FAQ repo, CheckIt support materials (LF5_audit.md: positive-rate key note, year slip, whole-number answers), Quiz 2 (1.4.3) and Midterm 1 (10A) item types. New item types LF5.f–i added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (cost; shrinking town in calendar years; leaky bucket with a negative slope; phone plan where x counts additional lines), Putting It Together 6 (rideshare model from two data points; two plans and break-even; candle model with intercepts and domain; savings model from a table with a round-up goal; ticket budget that rounds down; evaluate vs solve), Spot the Slip 1 (reporting x = years after as the calendar year), Looking Ahead 1 on the page (marginal cost: the slope for a linear model, approximated by the derivative for a curved one).

**Generator checks:** exact Fraction arithmetic, money held to whole cents (asserted), every solved input substituted back; all 12 templates pass 59 seeds each.

**Blind solve (step 1):** all 12 solved, no math errors. Fixed: two problems modeled the same town (Capeside) with contradictory numbers, so the slip uses its own towns; the shrinking town now loses at most 3% a year, and every "will be" year is in the future; plan comparison uses shirts/signs/mugs (not 80 dozen cookies); "vertical intercept" for H(t); "no interest" on the savings account; the larger bakery has its own fixed cost and a domain where its costs still rise; a table cell that showed "1{,}550" literally. **Compare (step 2):** ✅ 9 / ⚠️ 3 / ❌ 0. Fixed: units on the break-even answer ("28 shirts"); domain in interval notation, [0, 24]; "≈" for a rounded solution; dollar signs in the ticket key; the bridge now says calculus *approximates* marginal cost with the derivative (K′(1000) = 0.3 vs the one-more cost $0.2999). Shared fix: the blind packet mentions `figures/` only when a set has graphs.

**ChatGPT whole-page review (Dec 14):** every keyed answer correct; 5 findings, all fixed:
- **Ex 8(d)** (must fix): "first be at least $3,105" (the balance never equals the goal exactly).
- **Ex 9(b):** "Temporarily allow x to be any nonnegative real number" before solving C(x) = 170; (c) keeps the whole-ticket answer.
- **Ex 7(d):** the domain includes t = 24, when the height reaches 0; beyond it the formula predicts a negative height.
- **Ex 6(d):** at the break-even the savings exactly offset the setup fee; one more and they exceed it.
- **Ex 2(d–e):** "According to the model, …".

**Status:** all 12 problems (bridge included) `audited` and locked in `bank/ch1/LF5.lock.json`. Section 1.4 (LF2, LF3, LF5) complete.

## PR1 (section 1.5): in-house audit, Dec 14, 2026

**Sources:** TBIL CheckIt PR1 generator (no, one or two x-intercepts; standard or vertex form; a from −5 to 5), Dr. Romero's PR1 textbook section, the PR1/PR2 FAQ repo (172PR12FAQ), CheckIt support materials (PR1_audit.md: vertex marked by a square, CheckIt's printed vertex form), Quiz 2 (1.5.1a–b) and Midterm 1 (11A, 11B) item types. New item types PR1.d–g added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (standard form with two intercepts; standard form with none and a fractional vertex; vertex form with one intercept; vertex form with k ≠ 0), Putting It Together 6 (features with domain and range; completing the square with a ≠ 1; vertex form with x + h and a sketch; match four graphs; vertex and a point → a; same vertex, different a), Spot the Slip 1 (completing the square without multiplying by a when balancing), Looking Ahead 1 on the page (horizontal tangent at the vertex: derivative 0 gives x = −b/(2a)).

**Generator checks:** standard and vertex forms asserted equal with SymPy; every sketch point computed from the function; all 12 templates pass 24 seeds each. Visual check caught a display bug (−10/25 printed for −10/(2·5)) in four places and fixed it in the generator.

**Blind solve (step 1):** all 12 solved, no errors; every graph matched its alt text. Applied: CheckIt items' keys also state the max/min value; P9(c) says "a point that is not on the graph of f"; P10(b) asks how far above the vertex each graph is; the bridge no longer gives away the vertex; Graphs A–D redrawn on one common window. **Compare (step 2):** ✅ 10 / ⚠️ 1 / ❌ 1. The ❌ was the bridge's claim that "a maximum or minimum of a smooth function occurs where the derivative is 0" (false at endpoints; the converse fails too). It now says: at a local max or min of a smooth function, not at an endpoint, the derivative is 0; f(x) = x³ shows the reverse can fail. Also fixed: average rates as fractions (1/10, −1/10) with what their signs show; the axis named as a line in P5; alt text gives the vertical grid spacing and exact fractions.

**Status:** draft, awaiting Dr. Romero's ChatGPT page review; then audited and locked.

## PR2 (section 1.5): in-house audit, Dec 15, 2026

**Sources:** TBIL CheckIt PR2 generator (average age in years after 1900, projectile −16t² + bt + c, production cost), Dr. Romero's PR2 textbook section (balloon, revenue, barn fence, Check Your Understanding 3 on whole-number inputs), the PR1/PR2 FAQ repo (172PR12FAQ), CheckIt support materials (PR2_audit.md: CheckIt evaluates the minimum at the rounded input; x.5 rounding; keep time unrounded), Quiz 2 (1.5.2a–b) and Midterm 1 (12A, 12B) item types. New item types PR2.d–f added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (average age → calendar year; projectile from a height; projectile from the ground; machine-speed cost with whole-number settings), Putting It Together 6 (rooftop throw: s(0), vertex, landing by factoring, domain; revenue from a linear demand line; barn-wall pen; garden split into two pens; one height at two times and symmetry; raffle profit with a non-integer vertex), Spot the Slip 1 (reporting the vertex time as the maximum height), Looking Ahead 1 on the page (open-top box: a cubic has no vertex formula; the derivative locates the maximum).

**Generator checks:** all answers exact (Fraction) and asserted; factored forms checked with SymPy; whole-number answers checked against both neighbors; all 12 templates pass 39 seeds each. Heights use s(t), never h.

**Blind solve (step 1):** all 12 solved, every answer matched. Applied: P4 reframed (a total cost that falls as output rises was unrealistic) as a daily cost by machine speed with whole-number settings; P10 explains why costs outgrow sales; P6(d) asks for dollars; P5(c) now asks students to factor for the landing time instead of verifying s(3) = 0 (which gave away the domain). **Compare (step 2):** ✅ 6 / ⚠️ 6 / ❌ 0. Fixed: money in comparisons always shows cents; P5 factors as −8(2t + 1)(t − 3) with solutions in increasing order; units on Q(p), R(p) and the price; P7 names w in the prompt and gives the domain as an interval; P10(a) gives the vertex as a point; P12(a) states volume = base area × height.

**ChatGPT page review (Dec 15, 2026):** all keyed results correct; 1 Math, 3 Instructions, 1 Formatting, 0 Accessibility. Fixed: the Remember box now says the vertex is the optimum only when it is an allowed input (whole-number inputs compare the nearest allowed whole numbers; a vertex outside the allowed interval means checking the boundary) (must fix); P7 and P8 say "Use all … feet of fencing"; P12(b) limits its conclusion to the five tabled cuts; P6 revenue is per month; P9(a) says "1 second". CONVENTIONS updated.

**Status:** audited and locked (`bank/ch1/PR2.lock.json`). Every outcome rebuilds with locks passing.

## FN5 (section 1.6): in-house audit, Dec 15, 2026

**Sources:** TBIL CheckIt FN5 generator (five kinds: line, quadratic, cubic, square root, ax/(x + b); sum, difference, product, quotient; one composition formula and the other order at a number), Dr. Romero's FN5 textbook section (Activities 1–8, Check Your Understanding 1–3), the FN5 FAQ repo (172FN5FAQ), CheckIt support materials (FN5_audit.md: listing order is swapped, products left unexpanded, dividing by a fraction), Quiz 3 (1.6a, 1.6b) and Midterm 1 (5A, 5B) item types. New item types FN5.e–g added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (combine two polynomials; combine a square root with ax/(x + b), dividing by a fraction; composition of polynomials with the inside function listed first; a square root of a quadratic and a value through √15), Putting It Together 6 (sum, expanded product and both compositions, Mid 5B; tables with f(f(x)), an undefined lookup, solving f(g(x)) = k, and the domain and range of f∘g, Mid 5A; two graphs with an undefined composition and solving q(p(x)) = k, Q3 1.6b; where a quotient is defined; coupon and percent sale in both orders; domain of a composition with a square root, including g(f(x)) = x − 9 on [4, ∞)), Spot the Slip 1 (the first function listed treated as the outside one), Looking Ahead 1 on the page (weather balloon: rates multiply through a composition, a chain rule preview).

**Generator checks:** every composition built from its parts and checked with SymPy; quotient flips checked at test inputs; graph and table answers computed exactly (Fractions) and asserted; backward solves found from every preimage; all templates pass 24–39 seeds.

**Blind solve (step 1):** all 12 solved; every answer matched; both graphs match their alt text and tables. Applied: P9's price floor raised to $100 (at $75 one order went negative); P12 climb rate made realistic (240–330 m/min); P10(d) no longer gives away the form; P6(e) asks for sets; P8(b) avoids √1. **Compare (step 2):** ✅ 9 / ⚠️ 3 / ❌ 0. Fixed: perfect-square factors pulled out of radicals (√(9x² + 9) = 3√(x² + 1)); solution lists "x = 0, x = 2"; undefined wording follows CONVENTIONS; P5(e) shows the substitution; P11(a) reworded. CONVENTIONS: r added to function names.

**ChatGPT page review (Dec 16, 2026):** all keyed results correct; both graphs match their alt text and all 30 table entries; 3 Math, 1 Instructions, 1 Formatting, 0 Accessibility. Fixed: Exercise 12(c) now states the chain rule as d/dt T(A(t)) = T'(A(t))·A'(t), with the outer rate evaluated at the balloon's altitude (must fix); Exercise 9 says the $100 floor is on the original price and each discount applies to the current price; the Remember box adds the domain rules for combinations and compositions; quotient keys state their restrictions (generator computes them); graph tables are titled "Selected values of p(x)" (shared build; FN2's two table labels change wording only).

**Status:** audited and locked (`bank/ch1/FN5.lock.json`). Every outcome rebuilds with locks passing.

## FN6 (section 1.7): in-house audit, Dec 17, 2026

**Sources:** TBIL CheckIt FN6 generator ((ax + b)/(cx + d) with a, b, c, d four different sizes from 1, 2, 3, 5, 7 and random signs; or (x + b)^r + a with r in 1/7, 1/5, 1/3, 3, 5, 7), Dr. Romero's FN6 textbook section (Activities 1–8, Check Your Understanding 1–4), the FN6 FAQ repo (172fn6faq), CheckIt support materials (FN6_audit.md: Sage's printed forms, real odd roots), Quiz 3 (1.7a–c) and Midterm 1 (6A, 6B, with the "x ≥ 1" correction). New item types FN6.e–g added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (two fractions, one with a negative c and the plus-form equivalent; an odd power; an odd root), Putting It Together 6 (a fraction's inverse verified both ways with domains trading places, Q3 1.7a–b and Mid 6A; a correct and an incorrect candidate inverse; the horizontal line test on two graphs, an inverse value, and an interval where g is one-to-one, Q3 1.7c; a square restricted to x ≥ k, Mid 6B corrected; inverses from tables; a rideshare fare and its inverse with units), Spot the Slip 1 (the inverse confused with the reciprocal), Looking Ahead 1 on the page (slopes of inverses are reciprocals at mirrored points).

**Generator checks:** every inverse composed both ways in SymPy (sp.real_root for odd roots); both cleared-denominator forms of the verification asserted; graph values exact (Fractions) with spans of 2 so every half-unit value is a terminating decimal; every crossing of the stated horizontal line listed, never a line that only touches a turning point; all templates pass 24–30 seeds.

**Blind solve (step 1):** all 12 solved; every answer matched. Applied: P7 graphs redrawn (raw TeX had appeared in the value tables); P7(b) originally named two of three crossings, now lists every crossing; P7(d) asks for an interval where g is one-to-one (it repeated 7(b)); P10(d) replaced (it repeated 10(b)); P12(c) no longer names 12(b)'s point; fraction keys accept sign-flipped forms; "cube root" in place of "3th root". **Compare (step 2):** ✅ 8 / ⚠️ 4 / ❌ 0. Fixed: domains in interval notation with "the domain of f is the range of f⁻¹"; "intersects" per CONVENTIONS; P11(c) states its excluded value; bridge note uses math notation.

**ChatGPT page review (Dec 17, 2026):** all inverses and values correct; both graphs match their alt text and all 34 table entries; 5 Math, 2 Instructions, 1 Formatting, 0 Accessibility. Fixed: the Remember box and Exercise 5(b–c) state that each composition returns its input on the domain of the function applied first, with the excluded value (must fix); 7(c) reads across to the graph, then to the x-axis; 7(d) no longer states that g has no inverse; 8(a) attributes the shared output to the unrestricted quadratic; 8(b) takes the nonnegative square root; 10(b) states d ≥ the minimum fare; 12(c) adds the finite, nonzero slope condition. Table titles already read "Selected values of f(x)" since the FN5 change.

**Status:** audited and locked (`bank/ch1/FN6.lock.json`). Every outcome rebuilds with locks passing.

## FN4 (section 1.8): in-house audit, Dec 17, 2026

**Sources:** TBIL CheckIt FN4 generator (f is √(4 − x²), 4 − x² or 4 − |x| on [−2, 2], possibly negated; g = ±f(x ± b) ± c with b, c from 1 to 5; describe the sequence, then sketch), Dr. Romero's FN4 textbook section (Activities 1–16, Check Your Understanding 1–3), the FN4 FAQ repo (172FN4FAQ), CheckIt support materials (FN4_audit.md: CheckIt's order and phrasing; stretches and horizontal reflection taught beyond CheckIt), Quiz 3 (1.8a–b) and Midterm 1 (4A, 4B). New item types FN4.d–e added to `blueprints/ch1.md`.

**Problems (12):** CheckIt Practice 4 (half-circle, parabola piece, tent, and a shape that starts upside down; each describes the sequence and sketches g, with an answer graph), Putting It Together 6 (formula to words and words to formula with stretches and compressions, Q3 1.8a and Mid 4A; sketch −2f(x − 3) + 1 from a piecewise-linear graph with domain and range, Q3 1.8b and Mid 4B; one point through five transformations including f(2x) and f(−x); parent and formula from a parabola's graph; order matters, including f(2x + 4) = f(2(x + 2)); a square-root graph with both reflections), Spot the Slip 1 (an inside shift read in the wrong direction), Looking Ahead 1 on the page (how shifts, stretches and inside factors change tangent slopes, a chain rule preview).

**Generator checks:** every point map (u, v) → (u + c, av + d) checked against g's formula in SymPy; inside-factor maps solved exactly; parent key points exact; answer graphs drawn from the same transformed functions; all templates pass 14–19 seeds.

**Blind solve (step 1):** all 12 solved; no errors; every graph matches its alt text and key-point table. Applied: CheckIt graphs use a neutral window symmetric about the origin (the fitted window hinted at the shift's direction); Problem 6 defines g up front and asks for the images of the five points; keys accept the alternative valid orders (stretch and reflection either way; shift-then-reflect for f(−(x − c)); shift-then-compress for f(2x + 4)); Problem 8's graph text no longer names the parabola. **Compare (step 2):** ✅ 5 / ⚠️ 7 / ❌ 0. Fixed: every description uses CheckIt's phrasing ("shifted right by 2, …, and then shifted down by 1"); exact fractions in point answers; one compression wording throughout ("compressed by a factor of ½"); Problem 8's figure uses equal axis scales with room around the curve; Spot the Slip key shortened.

**ChatGPT page review (Dec 17, 2026):** all keyed results correct; 11 graphs and 34 table entries match; 0 Math, 2 Instructions. Fixed: Exercise 5(b) asks where the given point moves under part (a)'s transformations; Exercises 1–4 keys say the sideways shift may come anywhere in the sequence (reflection before the vertical shift), or that two shifts may come in either order. Exercise 6(a) already stated this.

**Status:** audited and locked (`bank/ch1/FN4.lock.json`). Every outcome rebuilds with locks passing.
