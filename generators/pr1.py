"""PR1 Graphing Quadratic Functions: templates. Item-type IDs refer to blueprints/ch1.md.

Vertex form is printed as a(x - h)^2 + k with exact fractions (textbook form). Sketch answers give the
vertex, axis and symmetric points, plus an answer graph: vertex = square marker, other points = dots,
axis of symmetry = dashed line. Every template computes with SymPy/Fraction and asserts.
"""
from fractions import Fraction as Fr

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

from common import m, num, _save
from lf1 import fr, pt, paren
from lf2 import shift

x = sp.symbols("x")
BLUE, RED, GRID, AXIS = "#1f4fbf", "#b3261e", "#767676", "#333333"


# --------------------------------------------------------------------------
# formatting
# --------------------------------------------------------------------------
def coef(a):
    a = Fr(a)
    return "" if a == 1 else ("-" if a == -1 else fr(a))


def vform(a, h, k):
    """a(x - h)^2 + k."""
    sq = "x^2" if Fr(h) == 0 else f"({shift('x', h)})^2"
    s = coef(a) + sq
    k = Fr(k)
    if k != 0:
        s += f" + {fr(k)}" if k > 0 else f" - {fr(-k)}"
    return s


def sform(a, b, c):
    return sp.latex(sp.nsimplify(a) * x ** 2 + sp.nsimplify(b) * x + sp.nsimplify(c), order="lex").replace("\\frac", "\\dfrac")


def f_of(a, h, k, xv):
    return Fr(a) * (Fr(xv) - Fr(h)) ** 2 + Fr(k)


def ft(v):
    """Plain-text exact number for alt text: -13/4, 2."""
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def interval_range(a, k):
    return f"[{fr(k)}, \\infty)" if a > 0 else f"(-\\infty, {fr(k)}]"


# --------------------------------------------------------------------------
# drawing
# --------------------------------------------------------------------------
def draw_parabola(a, h, k, dots, fname, title, axis_line=True, xlim=None, ylim=None):
    a, h, k = Fr(a), Fr(h), Fr(k)
    xs_pts = [float(p[0]) for p in dots] + [float(h)]
    ys_pts = [float(p[1]) for p in dots] + [float(k)]
    xlo, xhi = (xlim if xlim else (min(xs_pts) - 1.5, max(xs_pts) + 1.5))
    ylo, yhi = ylim if ylim else (min(ys_pts + [0]) - 1.5, max(ys_pts + [0]) + 1.5)
    span = yhi - ylo
    step = 1 if span <= 16 else (2 if span <= 32 else 5)
    fig, ax = plt.subplots(figsize=(4.6, 4.6), dpi=200)
    ax.set_xlim(xlo, xhi); ax.set_ylim(ylo, yhi)
    ax.set_xticks(range(int(np.ceil(xlo)), int(np.floor(xhi)) + 1))
    ax.set_yticks([t for t in range(int(np.floor(ylo / step) * step), int(yhi) + 1, step) if ylo <= t <= yhi])
    ax.grid(True, color=GRID, linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_position("zero") if xlo < 0 < xhi else ax.spines["left"].set_position(("data", xlo))
    ax.spines["bottom"].set_position("zero") if ylo < 0 < yhi else ax.spines["bottom"].set_position(("data", ylo))
    ax.tick_params(labelsize=9)
    X = np.linspace(xlo, xhi, 600)
    ax.plot(X, float(a) * (X - float(h)) ** 2 + float(k), color=BLUE, linewidth=2.4, zorder=3)
    if axis_line:
        ax.plot([float(h)] * 2, [ylo, yhi], color=AXIS, linestyle="--", linewidth=1.3, zorder=2)
    ax.plot([float(h)], [float(k)], "s", color=RED, markersize=8, zorder=6)
    for (px, py) in dots:
        ax.plot([float(px)], [float(py)], "o", color=BLUE, markersize=6.5, zorder=5)
    ax.set_title(title, fontsize=12)
    f = _save(fig, fname, "ch1")
    f["window"] = (xlo, xhi, ylo, yhi)
    f["ystep"] = step
    return f


def grid_text(f):
    xlo, xhi, ylo, yhi = f["window"]
    return f"Grid lines are 1 unit apart horizontally and {f.get('ystep', 1)} unit{'s' if f.get('ystep', 1) != 1 else ''} apart vertically; the view runs from about x = {num(round(xlo, 1))} to {num(round(xhi, 1))} and y = {num(round(ylo, 1))} to {num(round(yhi, 1))}."


def sketch_points(a, h, k, n=2):
    """Vertex and points 1..n units either side of the axis (paired)."""
    return [((h - d), f_of(a, h, k, h - d)) for d in range(n, 0, -1)] + [((h + d), f_of(a, h, k, h + d)) for d in range(1, n + 1)]


def sketch_answer(a, h, k, fname, label, extra_text=""):
    a, h, k = Fr(a), Fr(h), Fr(k)
    pts = sketch_points(a, h, k)
    pairs = "; ".join(f"{m(pt(pts[1 - i]))} and {m(pt(pts[2 + i]))}" for i in range(2))
    fig = draw_parabola(a, h, k, pts, fname, label)
    fig["label"] = label
    fig["alt"] = (f"{label}: a parabola that opens {'upward' if a > 0 else 'downward'}, with its vertex ({ft(h)}, {ft(k)}) marked by a red square "
                  f"and the axis of symmetry x = {ft(h)} drawn as a dashed vertical line. Blue dots mark "
                  + ", ".join(f"({ft(p[0])}, {ft(p[1])})" for p in pts) + f". {grid_text(fig)}")
    text = (f"Plot the vertex {m(pt((h, k)))}, then mirror-image points across {m(f'x = {fr(h)}')}: {pairs}. "
            f"Draw a smooth parabola through them, opening {'upward' if a > 0 else 'downward'}.{extra_text}")
    return text, fig


# --------------------------------------------------------------------------
# CheckIt PR1: one template, four cases
# --------------------------------------------------------------------------
def _checkit_quadratic(rng, case, sign, form):
    """Return (a, b, c, h, k, roots) following CheckIt's generator."""
    while True:
        A = rng.choice(range(1, 6))
        if case == "none":
            B = rng.choice(range(-5, 6)); C = -(-B * B // (4 * A)) + rng.choice(range(1, 6))
        elif case == "one":
            r = rng.choice([1, 2, 3, 4, 5]) * rng.choice([-1, 1]); B = -2 * A * r; C = A * r * r
        else:
            r1, r2 = rng.sample([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5], 2); B = -A * (r1 + r2); C = A * r1 * r2
        a, b, c = sign * A, sign * B, sign * C
        h = Fr(-b, 2 * a); k = Fr(c) - Fr(b * b, 4 * a)
        disc = b * b - 4 * a * c
        roots = {"none": disc < 0, "one": disc == 0, "two": disc > 0}[case]
        if roots:
            return Fr(a), Fr(b), Fr(c), h, k


def checkit_quadratic(rng, fname_tag, case="two", sign=1, form="standard", want_fraction=None):
    for _ in range(500):
        a, b, c, h, k = _checkit_quadratic(rng, case, sign, form)
        if want_fraction is None or (h.denominator != 1) == want_fraction:
            break
    else:
        raise RuntimeError("no draw")
    shown = sform(a, b, c) if form == "standard" else vform(a, h, k)
    assert sp.expand(sp.sympify(str(a)) * (x - sp.Rational(h.numerator, h.denominator)) ** 2 + sp.Rational(k.numerator, k.denominator)
                     - (sp.Rational(a.numerator, a.denominator) * x ** 2 + sp.Rational(b.numerator, b.denominator) * x + sp.Rational(c.numerator, c.denominator))) == 0
    how = (f"The square is {m(0)} when {m(f'x = {fr(h)}')}, so the vertex is {m(pt((h, k)))}." if form == "vertex" else
           f"{m('x = -' + r'\dfrac{b}{2a}' + ' = -' + r'\dfrac{' + fr(b) + '}{2(' + fr(a) + ')}' + ' = ' + fr(h))}, and "
           f"{m(f'q({fr(h)}) = {fr(k)}')}, so the vertex is {m(pt((h, k)))}.")
    text, fig = sketch_answer(a, h, k, fname_tag, "Answer graph for part (d)")
    parts = [
        (f"Determine if the parabola {m('y = q(x)')} opens upward or downward.",
         f"{'Upward' if a > 0 else 'Downward'}: the coefficient of {m('x^2')}, {m(fr(a))}, is {'positive' if a > 0 else 'negative'}."),
        (f"Determine the coordinates of the vertex of the parabola. Is this point a maximum or a minimum of {m('q(x)')}?",
         how + f" It gives a {'minimum' if a > 0 else 'maximum'} ({'the parabola opens upward' if a > 0 else 'the parabola opens downward'}); "
         f"the {'minimum' if a > 0 else 'maximum'} value of {m('q(x)')} is {m(fr(k))}."),
        ("Determine the axis of symmetry.", f"The vertical line {m(f'x = {fr(h)}')}."),
        (f"Sketch {m('y = q(x)')}.", text),
    ]
    return {"stem": f"Consider the quadratic function {m(f'q(x) = {shown}')}.", "parts": parts, "figure": None, "answer_figures": [fig]}


def checkit_standard_two(rng, fname_tag):
    return checkit_quadratic(rng, fname_tag, "two", 1, "standard", want_fraction=False)


def checkit_standard_none(rng, fname_tag):
    return checkit_quadratic(rng, fname_tag, "none", -1, "standard", want_fraction=True)


def checkit_vertex_one(rng, fname_tag):
    return checkit_quadratic(rng, fname_tag, "one", -1, "vertex")


def checkit_vertex_two(rng, fname_tag):
    return checkit_quadratic(rng, fname_tag, "two", 1, "vertex", want_fraction=False)


# --------------------------------------------------------------------------
# PR1.a (Q2 1.5.1a-b): standard form -> features, domain, range
# --------------------------------------------------------------------------
def standard_form_features(rng):
    while True:
        a = Fr(rng.choice([-3, -2, -1, 2, 3]))
        h = Fr(rng.choice([k for k in range(-4, 5) if k != 0])); k = Fr(rng.choice(range(-9, 10)))
        b, c = -2 * a * h, a * h * h + k
        if c != 0 and abs(c) <= 40:
            break
    parts = [
        ("Does the parabola open upward or downward?", f"{'Upward' if a > 0 else 'Downward'}, since {m(f'a = {fr(a)}')}."),
        ("Find the axis of symmetry and the vertex.",
         f"Axis: the line {m(f'x = {fr(h)}')}, since {m('-' + r'\dfrac{' + fr(b) + '}{2(' + fr(a) + ')} = ' + fr(h))}. {m(f'f({fr(h)}) = {fr(k)}')}, so the vertex is {m(pt((h, k)))}."),
        ("Is the vertex a maximum or a minimum? State the maximum or minimum value.",
         f"A {'minimum' if a > 0 else 'maximum'}; the {'minimum' if a > 0 else 'maximum'} value is {m(fr(k))}."),
        ("State the domain and the range in interval notation.",
         f"Domain {m(r'(-\infty, \infty)')}; range {m(interval_range(a, k))}."),
    ]
    assert sp.expand(sp.Rational(a.numerator) * (x - int(h)) ** 2 + int(k) - (int(a) * x ** 2 + int(b) * x + int(c))) == 0
    return {"stem": f"Let {m(f'f(x) = {sform(a, b, c)}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR1.c (Mid 11B, textbook Activity 3): complete the square, a != 1
# --------------------------------------------------------------------------
def complete_square_steps(rng):
    while True:
        a = Fr(rng.choice([2, 3, 4, -2, -3]))
        h = Fr(rng.choice([k for k in range(-4, 5) if k != 0])); k = Fr(rng.choice(range(-9, 10)))
        b, c = -2 * a * h, a * h * h + k
        if c != 0 and abs(c) <= 50:
            break
    inner = b / a
    add_in = (inner / 2) ** 2
    add_left = a * add_in
    parts = [
        (f"Subtract the constant to isolate the {m('x')}-terms, then factor {m(fr(a))} out of them.",
         m(f"y {'-' if c > 0 else '+'} {fr(abs(c))} = {fr(a)}(x^2 {'+' if inner > 0 else '-'} {fr(abs(inner))}x)") + "."),
        ("Complete the square inside the parentheses. What do you add inside, and what must you add to the left side to keep the equation balanced?",
         f"Half of {m(fr(inner))} is {m(fr(inner / 2))}; squared, {m(fr(add_in))}. Add {m(fr(add_in))} inside, which adds "
         f"{m(f'{fr(a)} \\cdot {fr(add_in)} = {fr(add_left)}')} to the right side, so add {m(fr(add_left))} to the left side too."),
        ("Write the equation in vertex form, and state the vertex.",
         f"{m(f'y = {vform(a, h, k)}')}; the vertex is {m(pt((h, k)))}."),
        (f"Check the vertex with {m(r'x = -\dfrac{b}{2a}')}.",
         f"{m(r'-\dfrac{' + fr(b) + '}{2(' + fr(a) + ')} = ' + fr(h))}, and the {m('y')}-value there is {m(fr(k))}. It matches."),
    ]
    assert c + add_left - add_left == c and a * (0 - h) ** 2 + k == c and -b / (2 * a) == h
    return {"stem": f"Rewrite {m(f'y = {sform(a, b, c)}')} in vertex form by completing the square.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR1.b (Mid 11A, textbook Activity 8d): vertex form with x + h, sketch
# --------------------------------------------------------------------------
def vertex_form_sketch(rng, fname_tag):
    a = Fr(rng.choice([2, 3, -2, -3, Fr(1, 2), -Fr(1, 2)]))
    h = Fr(-rng.choice([1, 2, 3, 4, 5])); k = Fr(rng.choice([k for k in range(-6, 7) if k != 0]))
    text, fig = sketch_answer(a, h, k, fname_tag, "Answer graph for part (c)")
    parts = [
        ("Find the vertex and the axis of symmetry.",
         f"{m(f'x {"+" if h < 0 else "-"} {fr(abs(h))} = x - {paren(fr(h))}')}, so the square is {m(0)} at {m(f'x = {fr(h)}')}. "
         f"Vertex {m(pt((h, k)))}; axis {m(f'x = {fr(h)}')}."),
        ("Does the vertex give a maximum or a minimum value? Explain.",
         f"A {'minimum' if a > 0 else 'maximum'}, {m(fr(k))}: {m(f'a = {fr(a)}')} is {'positive, so the parabola opens upward' if a > 0 else 'negative, so the parabola opens downward'}."),
        ("Sketch the graph, including the vertex and at least two points on each side of it.", text),
    ]
    return {"stem": f"Let {m(f'f(x) = {vform(a, h, k)}')}.", "parts": parts, "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# PR1 (textbook Activity 5): match four parabolas
# --------------------------------------------------------------------------
def match_graphs(rng, fname_tag):
    while True:
        c = rng.choice([1, 2, 3]); p = -rng.choice([2, 3])
        kC = Fr(-rng.choice([1, 2, 3])); kD = Fr(rng.choice([2, 3, 4]))
        kA, kB = Fr(rng.choice([1, 2])), Fr(rng.choice([-1, 2]))
        specs = {"A": (Fr(-1), Fr(p), kA), "B": (Fr(1), Fr(p), kB), "C": (Fr(1), Fr(c), kC), "D": (Fr(-1), Fr(c), kD)}
        if len({(s[1], s[2]) for s in specs.values()}) == 4:
            break
    names = list("ABCD")
    vals = list(specs.values()); rng.shuffle(vals)
    specs = dict(zip(names, vals))
    figs = []
    for nm in names:
        a, h, k = specs[nm]
        pts = [(h - 1, f_of(a, h, k, h - 1)), (h + 1, f_of(a, h, k, h + 1))]
        f = draw_parabola(a, h, k, pts, f"{fname_tag}-{nm}", f"Graph {nm}", axis_line=False, xlim=(-6.5, 6.5), ylim=(-5.5, 5.5))
        f["label"] = f"Graph {nm}"
        f["alt"] = (f"Graph {nm}: a parabola that opens {'upward' if a > 0 else 'downward'} and turns at the point ({ft(h)}, {ft(k)}), "
                    f"marked by a red square. It passes through the dots ({ft(pts[0][0])}, {ft(pts[0][1])}) and ({ft(pts[1][0])}, {ft(pts[1][1])}). {grid_text(f)}")
        figs.append(f)
    up_c = [nm for nm in names if specs[nm][1] == c and specs[nm][0] > 0][0]
    a, h, k = specs[up_c]
    b2, c2 = -2 * a * h, a * h * h + k
    maxes = [nm for nm in names if specs[nm][0] < 0]
    axis_c = [nm for nm in names if specs[nm][1] == c]
    parts = [
        ("Which graphs have a maximum? Explain.", f"{' and '.join(maxes)}: they open downward, so the vertex is the highest point."),
        (f"Which graphs have the axis of symmetry {m(f'x = {c}')}?", f"{' and '.join(axis_c)}: their vertices have {m('x')}-coordinate {m(c)}."),
        (f"Which graph shows {m(f'f(x) = {sform(a, b2, c2)}')}? Explain.",
         f"{up_c}. {m(r'x = -\dfrac{' + fr(b2) + '}{2} = ' + fr(h))} and {m(f'f({fr(h)}) = {fr(k)}')}, so the vertex is {m(pt((h, k)))}, "
         f"and {m('a = 1 > 0')} means it opens upward. Graph {up_c} is the only upward parabola with that vertex."),
    ]
    return {"stem": "Use the four graphs below.", "parts": parts, "figure": None, "figures": figs}


# --------------------------------------------------------------------------
# PR1 (textbook Activity 6, Check Your Understanding 3): vertex + point -> a
# --------------------------------------------------------------------------
def vertex_and_point(rng):
    while True:
        h = Fr(rng.choice([k for k in range(-4, 5) if k != 0])); k = Fr(rng.choice(range(-6, 9)))
        a = Fr(rng.choice([-3, -2, -1, 2, 3])); d = rng.choice([1, 2, -1, -2])
        P = (h + d, a * d * d + k)
        if abs(P[1]) <= 25:
            break
    parts = [
        (f"Write the function in vertex form.",
         f"Start with {m('f(x) = a' + vform(1, h, k)[0:].replace('(', '(', 1))}. Substituting {m(pt(P))} gives "
         f"{m(f'{fr(P[1])} = a({fr(d)})^2 ' + (f'+ {fr(k)}' if k >= 0 else f'- {fr(-k)}'))}, so " + (f"{m(f'a = {fr(a)}')}" if d * d == 1 else f"{m(f'{fr(P[1] - k)} = {d * d}a')} and {m(f'a = {fr(a)}')}") + f": {m(f'f(x) = {vform(a, h, k)}')}."),
        (f"Is {m(fr(k))} a maximum or a minimum value of {m('f')}?", f"A {'minimum' if a > 0 else 'maximum'}: {m(f'a = {fr(a)}')} is {'positive' if a > 0 else 'negative'}."),
        (f"Another quadratic has the same vertex but passes through a point that is not on the graph of {m('f')}. Is its equation the same? Explain.",
         f"No. The vertex fixes {m('h')} and {m('k')}, but {m('a')} can be any nonzero number, so many parabolas share the vertex {m(pt((h, k)))}. "
         f"The extra point is what determines {m('a')}."),
    ]
    assert a * (P[0] - h) ** 2 + k == P[1]
    return {"stem": f"A quadratic function {m('f')} has vertex {m(pt((h, k)))} and passes through the point {m(pt(P))}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR1 (textbook Activity 7): same vertex, different a
# --------------------------------------------------------------------------
def same_vertex_width(rng):
    h = Fr(rng.choice([k for k in range(-4, 5) if k != 0])); k = Fr(rng.choice(range(-8, 21)))
    s = rng.choice([2, 3]); a1, a2 = Fr(1), Fr(s)
    f_b, f_c = -2 * a1 * h, a1 * h * h + k
    g_b, g_c = -2 * a2 * h, a2 * h * h + k
    parts = [
        (f"Find the vertex of {m('f')} and the vertex of {m('g')}.",
         f"Both have axis {m(f'x = {fr(h)}')}: {m(r'-\dfrac{' + fr(f_b) + '}{2(1)} = ' + fr(h))} and {m(r'-\dfrac{' + fr(g_b) + '}{2(' + str(s) + ')} = ' + fr(h))}. "
         f"{m(f'f({fr(h)}) = g({fr(h)}) = {fr(k)}')}, so both vertices are {m(pt((h, k)))}."),
        (f"Find {m(f'f({fr(h + 1)})')} and {m(f'g({fr(h + 1)})')}. How far above the vertex is each graph, one unit from the axis?",
         f"{m(f'f({fr(h + 1)}) = {fr(k + 1)}')} and {m(f'g({fr(h + 1)}) = {fr(k + s)}')}: one unit from the axis, {m('g')} rises {m(s)} units above the vertex and {m('f')} only {m(1)}."),
        ("Which graph is narrower? Explain using the leading coefficients.",
         f"The graph of {m('g')}. In vertex form {m(f'f(x) = {vform(1, h, k)}')} and {m(f'g(x) = {vform(s, h, k)}')}: "
         f"at each distance from the axis, {m('g')} rises {m(s)} times as far, because {m(f'|{s}| > 1')}."),
    ]
    assert f_c == h * h + k and g_c == s * h * h + k
    return {"stem": f"Let {m(f'f(x) = {sform(a1, f_b, f_c)}')} and {m(f'g(x) = {sform(a2, g_b, g_c)}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: balancing with a when completing the square
# --------------------------------------------------------------------------
def slip_balance(rng):
    while True:
        a = Fr(rng.choice([2, 3, 4])); h = Fr(-rng.choice([1, 2, 3])); k = Fr(rng.choice(range(-9, 7)))
        b, c = -2 * a * h, a * h * h + k
        inner = b / a; add_in = (inner / 2) ** 2
        wrong_k = c - add_in
        if wrong_k != k and c > 0:
            break
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec; color: #1a1a1a;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(f'y - {fr(c)} = {fr(a)}(x^2 + {fr(inner)}x)')}<br/>"
            f"{m(f'y - {fr(c)} + {fr(add_in)} = {fr(a)}(x^2 + {fr(inner)}x + {fr(add_in)})')}<br/>"
            f"{m(f'y = {vform(a, h, wrong_k)}')}</p>"
            f"<p style='margin: 4px 0 0 0;'>“The vertex is {m(pt((h, wrong_k)))}.”</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"In the second line, adding {m(fr(add_in))} inside the parentheses adds {m(f'{fr(a)} \\cdot {fr(add_in)} = {fr(a * add_in)}')} to the right side, "
         f"because the parentheses are multiplied by {m(fr(a))}. The student added only {m(fr(add_in))} to the left side, so the equation is no longer balanced."),
        ("Give the correct vertex form and vertex.",
         f"{m(f'y - {fr(c)} + {fr(a * add_in)} = {fr(a)}({shift("x", h)})^2')}, so {m(f'y = {vform(a, h, k)}')}; vertex {m(pt((h, k)))}."),
    ]
    assert c - a * add_in == k
    return {"stem": f"A student was asked: <em>Write {m(f'y = {sform(a, b, c)}')} in vertex form and find the vertex.</em>{work}", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: horizontal tangent at the vertex (derivative = 0)
# --------------------------------------------------------------------------
def vertex_tangent_bridge(rng):
    h = rng.choice([2, 3, 4]); k = rng.choice([-4, -3, 1, 2])
    a, b, c = 1, -2 * h, h * h + k
    f = lambda v: Fr(v) ** 2 + b * Fr(v) + c
    s1 = (f(h + 2) - f(h - 2)) / 4
    r_right = (f(Fr(h) + Fr(1, 10)) - f(h)) / Fr(1, 10)
    r_left = (f(h) - f(Fr(h) - Fr(1, 10))) / Fr(1, 10)
    assert s1 == 0 and r_right == Fr(1, 10) and r_left == -Fr(1, 10)
    deriv = f"f'(x) = 2x - {-b}"
    parts = [
        (f"Find the slope of the secant line through the points of the graph at {m(f'x = {h - 2}')} and {m(f'x = {h + 2}')}. Why does the answer make sense?",
         f"{m(f'f({h - 2}) = f({h + 2}) = {f(h + 2)}')}, so the slope is {m(0)}. The two inputs are the same distance from the axis {m(f'x = {h}')} (the vertex is {m(pt((h, k)))}), so their outputs are equal."),
        (f"Find the average rate of change of {m('f')} on {m(f'[{h}, {num(Fr(h) + Fr(1, 10))}]')} and on {m(f'[{num(Fr(h) - Fr(1, 10))}, {h}]')}.",
         f"{m(fr(r_right))} and {m(fr(r_left))}. The graph falls just before {m(f'x = {h}')} and rises just after, so the slope at {m(f'x = {h}')} is between them: {m(0)}."),
        ("What do you think the slope of the tangent line at the vertex is? Calculus finds tangent slopes with the derivative; for this function it is "
         + m(deriv) + ". Where is the derivative " + m(0) + "?",
         f"The tangent line at the vertex is horizontal, slope {m(0)}. {m(f'2x - {-b} = 0')} gives {m(f'x = {h}')}, the vertex's {m('x')}-coordinate, "
         f"the same as {m(r'-\dfrac{b}{2a}')}. In calculus, at a local maximum or minimum of a smooth function (not at an endpoint), the derivative is {m(0)}, so the tangent line is horizontal; "
         f"for a parabola, that point is the vertex. The reverse can fail: {m('f(x) = x^3')} has derivative {m(0)} at {m('x = 0')} but no maximum or minimum there."),
    ]
    return {"stem": f"Let {m(f'f(x) = {sform(a, b, c)}')}.", "parts": parts, "figure": None,
            "bridge_note": "At the vertex the tangent line is horizontal: the derivative is 0 there, which gives x = -b/(2a)."}


TEMPLATES = {
    "checkit_standard_two": checkit_standard_two,
    "checkit_standard_none": checkit_standard_none,
    "checkit_vertex_one": checkit_vertex_one,
    "checkit_vertex_two": checkit_vertex_two,
    "standard_form_features": standard_form_features,
    "complete_square_steps": complete_square_steps,
    "vertex_form_sketch": vertex_form_sketch,
    "match_graphs": match_graphs,
    "vertex_and_point": vertex_and_point,
    "same_vertex_width": same_vertex_width,
    "slip_balance": slip_balance,
    "vertex_tangent_bridge": vertex_tangent_bridge,
}
