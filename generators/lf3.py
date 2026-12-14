"""LF3 Graphs of Linear Equations: templates. Item-type IDs refer to blueprints/ch1.md.

Graphing answers: the key names two points the line passes through (and, where useful, the slope
move between them) and shows an answer graph with full alt text (the answer is not secret there).
Grid: CheckIt's -8 to 8. Every template computes with Fraction and asserts that each named point
lies on the line it describes.
"""
from fractions import Fraction as Fr

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from common import m, num, _save
from lf1 import fr, pt, paren
from lf2 import si, ps, std, on_line, coef_x

W = 8
BLUE, RED, GRID = "#1f4fbf", "#b3261e", "#767676"


# --------------------------------------------------------------------------
# drawing
# --------------------------------------------------------------------------
def _axes(window=W, xlabel="x", ylabel="y"):
    lo, hi = -window, window
    fig, ax = plt.subplots(figsize=(4.6, 4.6), dpi=200)
    ax.set_xlim(lo - 0.5, hi + 0.5); ax.set_ylim(lo - 0.5, hi + 0.5); ax.set_aspect("equal")
    ticks = list(range(lo, hi + 1))
    ax.set_xticks(ticks); ax.set_yticks(ticks)
    ax.grid(True, color=GRID, linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.tick_params(labelsize=9)
    ax.set_xticklabels([str(t) if t != 0 and t % 2 == 0 else "" for t in ticks])
    ax.set_yticklabels([str(t) if t != 0 and t % 2 == 0 else "" for t in ticks])
    ax.text(hi + 0.4, 0.3, xlabel, fontsize=12, ha="right")
    ax.text(0.3, hi + 0.4, ylabel, fontsize=12, va="top")
    return fig, ax


def draw(lines, fname, title, window=W):
    """lines: list of dicts with either (m, b) or vx (a vertical line x = vx); optional dots, label, label_at."""
    fig, ax = _axes(window)
    styles = [(BLUE, "-"), (RED, "--")]
    for i, L in enumerate(lines):
        color, style = styles[i % 2]
        if L.get("vx") is not None:
            ax.plot([float(L["vx"])] * 2, [-window - 0.5, window + 0.5], color=color, linestyle=style, linewidth=2.4, zorder=3)
        else:
            xs = np.linspace(-window - 0.5, window + 0.5, 400)
            ax.plot(xs, float(L["m"]) * xs + float(L["b"]), color=color, linestyle=style, linewidth=2.4, zorder=3)
        for (px, py) in L.get("dots", []):
            ax.plot([float(px)], [float(py)], "o", color=color, markersize=7, zorder=5)
            if L.get("dot_labels"):
                ax.text(float(px) + 0.35, float(py) + 0.35, f"({num(px)}, {num(py)})", fontsize=11, color="#111111", zorder=6,
                        bbox=dict(facecolor="white", edgecolor="none", pad=1))
        if L.get("label"):
            lx, ly = L["label_at"]
            ax.text(float(lx), float(ly), L["label"], fontsize=12, color=color, zorder=6,
                    bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.set_title(title, fontsize=12)
    return _save(fig, fname, "ch1")


def in_window(p, window=W):
    return all(-window <= Fr(c) <= window for c in p)


def direction(mm):
    mm = Fr(mm)
    return "rises" if mm > 0 else ("falls" if mm < 0 else "is horizontal")


def answer_fig(lines, fname, label, alt, window=W):
    f = draw(lines, fname, label, window)
    f["label"] = label
    f["alt"] = alt
    return f


def grid_note(window=W):
    return f"Grid lines are 1 unit apart, and both axes run from {-window} to {window}."


def second_point(P, mm, rng=None, window=W):
    """A second point from P using the slope as rise over run (run = denominator), staying on the grid."""
    mm = Fr(mm)
    run, rise = mm.denominator, mm.numerator
    for k in (1, -1, 2, -2):
        Q = (Fr(P[0]) + k * run, Fr(P[1]) + k * rise)
        if in_window(Q, window):
            return Q, k * rise, k * run
    raise RuntimeError("no second point on the grid")


def slope_as_move(mm, rise, run):
    """'-\\dfrac{3}{2} = \\dfrac{-3}{2}' only when the signed rise/run reads differently."""
    shown = fr(mm)
    alt = r'\dfrac{' + str(rise) + '}{' + str(run) + '}'
    return shown if (Fr(mm) > 0 and run == Fr(mm).denominator) else f"{shown} = {alt}"


def move_words(rise, run):
    h = f"right {abs(run)}" if run > 0 else f"left {abs(run)}"
    v = f"up {abs(rise)}" if rise > 0 else f"down {abs(rise)}"
    return f"{h} and {v}"


def line_key(P, Q, mm):
    return (f"Plot {m(pt(P))} and {m(pt(Q))}, then draw the line through them, extended past both "
            f"(slope {m(fr(mm))}; it {direction(mm)} from left to right).")


def line_alt(P, Q, mm, extra=""):
    return (f"Answer graph: a straight line that {direction(mm)} from left to right, drawn across the grid, with filled dots at "
            f"{pt(P)} and {pt(Q)}.{extra} {grid_note()}")


# --------------------------------------------------------------------------
# CheckIt task 1: line through two points (opposite quadrants, as CheckIt)
# --------------------------------------------------------------------------
def two_points_graph(rng, fname_tag):
    while True:
        if rng.random() < 0.5:
            P = (rng.choice(range(1, 8)), rng.choice(range(0, 8))); Q = (rng.choice(range(-7, 1)), rng.choice(range(-7, 1)))
        else:
            P = (rng.choice(range(1, 8)), rng.choice(range(-7, 1))); Q = (rng.choice(range(-7, 1)), rng.choice(range(0, 8)))
        if P[0] != Q[0] and P[1] != Q[1]:
            break
    mm = Fr(Q[1] - P[1], Q[0] - P[0]); bb = Fr(P[1]) - mm * P[0]
    assert on_line(mm, bb, P) and on_line(mm, bb, Q)
    fig = answer_fig([{"m": mm, "b": bb, "dots": [P, Q]}], fname_tag, "Answer graph", line_alt(P, Q, mm))
    return {"stem": "", "parts": [(f"Graph the line containing the points {m(pt(P))} and {m(pt(Q))}.", line_key(P, Q, mm))],
            "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# CheckIt task 2: slope and an intercept
# --------------------------------------------------------------------------
def slope_intercept_graph(rng, fname_tag):
    while True:
        mm = Fr(rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]))
        kind = rng.choice(["x", "y"])
        c = rng.choice([k for k in range(-6, 7) if k != 0])
        P = (c, 0) if kind == "x" else (0, c)
        try:
            Q, rise, run = second_point(P, mm)
            break
        except RuntimeError:
            continue
    bb = Fr(P[1]) - mm * P[0]
    assert on_line(mm, bb, P) and on_line(mm, bb, Q)
    ans = (f"The {m(kind)}-intercept {m(c)} is the point {m(pt(P))}. From it, slope {m(slope_as_move(mm, rise, run))} "
           f"means move {move_words(rise, run)} to {m(pt(Q))}. " + line_key(P, Q, mm))
    fig = answer_fig([{"m": mm, "b": bb, "dots": [P, Q]}], fname_tag, "Answer graph", line_alt(P, Q, mm))
    return {"stem": "", "parts": [(f"Graph the line whose slope is {m(fr(mm))} and whose {m(kind)}-intercept is {m(c)}.", ans)],
            "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# CheckIt task 3: x = c and y = c
# --------------------------------------------------------------------------
def horizontal_vertical_graph(rng, fname_tag):
    c1 = rng.choice([k for k in range(-7, 8) if k != 0]); c2 = rng.choice([k for k in range(-7, 8) if k != 0])
    f1 = answer_fig([{"vx": c1, "dots": [(c1, 0), (c1, 3)]}], f"{fname_tag}-a", "Answer graph for part (a)",
                    f"Answer graph for part (a): a vertical line crossing the x-axis at ({c1}, 0), with filled dots at ({c1}, 0) and ({c1}, 3). {grid_note()}")
    f2 = answer_fig([{"m": 0, "b": c2, "dots": [(0, c2), (3, c2)]}], f"{fname_tag}-b", "Answer graph for part (b)",
                    f"Answer graph for part (b): a horizontal line crossing the y-axis at (0, {c2}), with filled dots at (0, {c2}) and (3, {c2}). {grid_note()}")
    parts = [
        (m(f"x = {c1}"), f"A vertical line: every point has {m(f'x = {c1}')}, for example {m(pt((c1, 0)))} and {m(pt((c1, 3)))}. Its slope is undefined."),
        (m(f"y = {c2}"), f"A horizontal line: every point has {m(f'y = {c2}')}, for example {m(pt((0, c2)))} and {m(pt((3, c2)))}. Its slope is {m(0)}."),
    ]
    return {"stem": "Graph each line.", "parts": parts, "figure": None, "answer_figures": [f1, f2]}


# --------------------------------------------------------------------------
# CheckIt task 4: graph from an equation in each form
# --------------------------------------------------------------------------
def _nice_points(mm, bb, window=W):
    """Two points to plot: grid points if there are two, otherwise the intercepts."""
    lat = [(Fr(t), mm * t + bb) for t in range(-window, window + 1) if (mm * t + bb).denominator == 1 and abs(mm * t + bb) <= window]
    if len(lat) >= 2:
        return lat[0], lat[-1] if len(lat) == 2 else lat[len(lat) // 2 - (1 if len(lat) > 3 else 0)], True
    xi = -bb / mm
    return (Fr(0), bb), (xi, Fr(0)), False


def equation_forms_graph(rng, fname_tag):
    figs, parts = [], []
    # (a) point-slope
    P = (rng.choice(range(-6, 7)), rng.choice(range(-6, 7))); m1 = Fr(rng.choice([-3, -2, -1, 1, 2, 3]))
    Q, rise, run = second_point(P, m1)
    b1 = Fr(P[1]) - m1 * P[0]
    parts.append((m(ps(m1, P)), f"The equation shows the point {m(pt(P))} and slope {m(fr(m1))}. Move {move_words(rise, run)} to {m(pt(Q))}. "
                  + line_key(P, Q, m1)))
    figs.append(answer_fig([{"m": m1, "b": b1, "dots": [P, Q]}], f"{fname_tag}-a", "Answer graph for part (a)", "Answer graph for part (a): " + line_alt(P, Q, m1)[14:]))
    # (b) slope-intercept
    b2 = Fr(rng.choice(range(-6, 7))); m2 = Fr(rng.choice([k for k in [-3, -2, -1, 1, 2, 3] if k != m1]))
    P2 = (Fr(0), b2); Q2, rise, run = second_point(P2, m2)
    parts.append((m(si(m2, b2)), f"Start at the {m('y')}-intercept {m(pt(P2))}. Move {move_words(rise, run)} to {m(pt(Q2))}. " + line_key(P2, Q2, m2)))
    figs.append(answer_fig([{"m": m2, "b": b2, "dots": [P2, Q2]}], f"{fname_tag}-b", "Answer graph for part (b)", "Answer graph for part (b): " + line_alt(P2, Q2, m2)[14:]))
    # (c) standard form
    while True:
        A = rng.choice([k for k in range(-6, 7) if k != 0]); B = rng.choice([k for k in range(-6, 7) if k != 0]); C = rng.choice(range(-7, 8))
        m3, b3 = Fr(-A, B), Fr(C, B)
        if C != 0 and abs(b3) <= W and abs(-b3 / m3) <= W:
            break
    X, Y = (Fr(C, A), Fr(0)), (Fr(0), b3)
    assert A * X[0] + B * X[1] == C and A * Y[0] + B * Y[1] == C
    parts.append((m(std(A, B, C)),
                  f"Use the intercepts. Setting {m('y = 0')} gives {m(coef_x(A) + f' = {C}')}, so {m(pt(X))}; setting {m('x = 0')} gives "
                  f"{m(coef_x(B, 'y') + f' = {C}')}, so {m(pt(Y))}. " + line_key(X, Y, m3)))
    figs.append(answer_fig([{"m": m3, "b": b3, "dots": [X, Y]}], f"{fname_tag}-c", "Answer graph for part (c)", "Answer graph for part (c): " + line_alt(X, Y, m3)[14:]))
    return {"stem": "Graph each line.", "parts": parts, "figure": None, "answer_figures": figs}


# --------------------------------------------------------------------------
# LF3.a (Q2 1.4.2a): a point and an x-intercept -> equation, then graph
# --------------------------------------------------------------------------
def point_and_x_intercept(rng, fname_tag):
    while True:
        P = (rng.choice([k for k in range(-7, 8) if k != 0]), rng.choice([k for k in range(-7, 8) if k != 0]))
        a = rng.choice([k for k in range(-6, 7) if k != 0])
        if a != P[0]:
            mm = Fr(P[1], P[0] - a)
            if mm.denominator != 1:
                break
    X = (Fr(a), Fr(0)); bb = -mm * a
    assert on_line(mm, bb, P) and on_line(mm, bb, X)
    fig = answer_fig([{"m": mm, "b": bb, "dots": [P, X]}], fname_tag, "Answer graph for part (d)", "Answer graph for part (d): " + line_alt(P, X, mm)[14:])
    parts = [
        (f"Write the {m('x')}-intercept as a point.", f"{m(pt(X))}: on the {m('x')}-axis, the {m('y')}-coordinate is {m(0)}."),
        ("Find the slope of the line.", m(r"\dfrac{" + f"{P[1]} - 0" + "}{" + f"{P[0]} - {paren(a)}" + "} = " + fr(mm)) + "."),
        ("Write an equation for the line in slope-intercept or point-slope form.",
         f"{m(si(mm, bb))}, or {m(ps(mm, X))}."),
        ("Graph the line.", line_key(X, P, mm)),
    ]
    return {"stem": f"A line passes through the point {m(pt(P))} and has {m('x')}-intercept {m(a)}.", "parts": parts,
            "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# LF3.b (Q2 1.4.2b): both intercepts -> equation, then graph
# --------------------------------------------------------------------------
def two_intercepts(rng, fname_tag):
    while True:
        a = rng.choice([k for k in range(-6, 7) if k != 0]); b = rng.choice([k for k in range(-6, 7) if k != 0])
        mm = Fr(-b, a)
        if mm.denominator != 1:
            break
    X, Y = (Fr(a), Fr(0)), (Fr(0), Fr(b))
    assert on_line(mm, b, X)
    fig = answer_fig([{"m": mm, "b": b, "dots": [X, Y]}], fname_tag, "Answer graph for part (c)", "Answer graph for part (c): " + line_alt(X, Y, mm)[14:])
    parts = [
        ("Find the slope of the line.", f"The intercepts are the points {m(pt(X))} and {m(pt(Y))}, so the slope is "
         + m(r"\dfrac{" + f"{b} - 0" + "}{" + f"0 - {paren(a)}" + "} = " + fr(mm)) + "."),
        ("Write an equation for the line in slope-intercept form.", f"{m(si(mm, b))}: the {m('y')}-intercept gives {m(f'b = {b}')}."),
        ("Graph the line.", line_key(X, Y, mm)),
    ]
    return {"stem": f"A line has {m('x')}-intercept {m(a)} and {m('y')}-intercept {m(b)}.", "parts": parts,
            "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# LF3.c (Mid 9A): graph a point-slope equation and label two points
# --------------------------------------------------------------------------
def graph_point_slope(rng, fname_tag):
    while True:
        mm = Fr(rng.choice([-3, -2, -1, 1, 2, 3]), rng.choice([2, 3, 4]))
        if mm.denominator == 1:
            continue
        P = (rng.choice([k for k in range(-5, 6) if k != 0]), rng.choice([k for k in range(-5, 6) if k != 0]))
        if (P[0] < 0) != (P[1] < 0):
            try:
                Q, rise, run = second_point(P, mm)
                break
            except RuntimeError:
                continue
    bb = Fr(P[1]) - mm * P[0]
    assert on_line(mm, bb, P) and on_line(mm, bb, Q)
    fig = answer_fig([{"m": mm, "b": bb, "dots": [P, Q], "dot_labels": True}], fname_tag, "Answer graph for part (c)",
                     "Answer graph for part (c): " + line_alt(P, Q, mm, extra=" Each dot is labeled with its coordinates.")[14:])
    parts = [
        (f"Which point {m('(x_0, y_0)')} does this point-slope equation show? Check it by substituting.",
         f"{m(pt(P))}. At {m(f'x = {P[0]}')} the right side is {m(fr(mm) + '(0) = 0')}, so {m(f'y = {P[1]}')}."),
        ("Use the slope to find a second point on the line.",
         f"Slope {m(slope_as_move(mm, rise, run))}: from {m(pt(P))}, move {move_words(rise, run)} to {m(pt(Q))}. "
         f"(Any point reached by repeating or reversing this move is also correct.)"),
        ("Graph the line. Plot and label the point from part (a) and your second point from part (b).",
         f"Label {m(pt(P))} and {m(pt(Q))} (or your own second point) with their coordinates. " + line_key(P, Q, mm)),
    ]
    return {"stem": f"A line has the equation {m(ps(mm, P))}.", "parts": parts, "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# LF3.d (Mid 9B): vertical and horizontal lines through one point
# --------------------------------------------------------------------------
def vertical_horizontal_through(rng, fname_tag):
    P = (rng.choice([k for k in range(-6, 7) if k != 0]), rng.choice([k for k in range(-6, 7) if k != 0]))
    lx = P[0] + 0.3;
    fig = answer_fig([{"vx": P[0], "dots": [P], "label": "vertical", "label_at": (P[0] + 0.3, -7 if P[1] > 0 else 6.5)},
                      {"m": 0, "b": P[1], "dots": [], "label": "horizontal", "label_at": (-7.5 if P[0] > 0 else 3, P[1] + 0.4)}],
                     fname_tag, "Answer graph for parts (a) and (b)",
                     f"Answer graph for parts (a) and (b): a blue solid vertical line labeled 'vertical' and a red dashed horizontal line labeled 'horizontal', "
                     f"crossing at the filled dot {pt(P)}. The vertical line crosses the x-axis at ({P[0]}, 0); the horizontal line crosses "
                     f"the y-axis at (0, {P[1]}). {grid_note()}")
    parts = [
        (f"Graph the vertical line through the point, and write its equation.",
         f"{m(f'x = {P[0]}')}. Every point on it has {m('x')}-coordinate {m(P[0])}, for example {m(pt((P[0], 0)))}."),
        (f"Graph the horizontal line through the point, and write its equation.",
         f"{m(f'y = {P[1]}')}. Every point on it has {m('y')}-coordinate {m(P[1])}, for example {m(pt((0, P[1])))}."),
        (f"One of the equations {m('x = 0')} and {m('y = 0')} describes the {m('y')}-axis. Which one? Explain.",
         f"{m('x = 0')}. The {m('y')}-axis is the vertical line where every point has {m('x')}-coordinate {m(0)}. "
         f"({m('y = 0')} is the {m('x')}-axis.)"),
    ]
    return {"stem": f"Use the point {m(pt(P))}.", "parts": parts, "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# LF3.e (textbook Activity 8i): standard form with fractional intercepts
# --------------------------------------------------------------------------
def fractional_intercepts(rng, fname_tag):
    while True:
        A = rng.choice([k for k in range(-6, 7) if k != 0]); B = rng.choice([k for k in range(-6, 7) if k != 0])
        C = rng.choice([k for k in range(-9, 10) if k != 0])
        xi, yi = Fr(C, A), Fr(C, B)
        if xi.denominator != 1 and yi.denominator != 1 and abs(xi) <= 6 and abs(yi) <= 6:
            break
    mm = Fr(-A, B)
    X, Y = (xi, Fr(0)), (Fr(0), yi)
    assert A * xi == C and B * yi == C
    def between(v):
        lo = v.__floor__()
        return f"between {m(lo)} and {m(lo + 1)}, about {m(num(round(float(v), 2)))}"
    lat = [(Fr(t), mm * t + yi) for t in range(-W, W + 1) if (mm * t + yi).denominator == 1 and abs(mm * t + yi) <= W]
    fig = answer_fig([{"m": mm, "b": yi, "dots": [X, Y]}], fname_tag, "Answer graph for part (b)",
                     f"Answer graph for part (b): a straight line that {direction(mm)} from left to right, with filled dots at the "
                     f"x-intercept ({xi.numerator}/{xi.denominator}, 0), about {num(round(float(xi), 2))}, and the y-intercept "
                     f"(0, {yi.numerator}/{yi.denominator}), about {num(round(float(yi), 2))}. {grid_note()}")
    parts = [
        ("Find both intercepts, and write each as a point.",
         f"{m('y = 0')}: {m(coef_x(A) + f' = {C}')}, so {m(pt(X))}. {m('x = 0')}: {m(coef_x(B, 'y') + f' = {C}')}, so {m(pt(Y))}."),
        ("Graph the line, and show approximately where it crosses each axis.",
         f"Plot {m(pt(X))} on the {m('x')}-axis, {between(xi)}, and {m(pt(Y))} on the {m('y')}-axis, {between(yi)}. "
         f"Draw the line through them, extended past both. "
         + (f"(You may instead plot whole-number points on the line, such as {m(pt(lat[0]))} and {m(pt(lat[1]))}, and check that the line crosses the axes near the intercepts.)" if len(lat) >= 2 else "")),
        ("Find the slope, and use it to explain how you could check your graph.",
         f"Slope {m(fr(mm))} (from {m(si(mm, yi))}). From an intercept, a move of {m(mm.denominator)} right and "
         f"{m(abs(mm.numerator))} {'up' if mm > 0 else 'down'} should land on your line again. "
         + (f"Easier to see on the grid: check that your line passes through whole-number points such as {m(pt(lat[0]))} and {m(pt(lat[1]))}." if len(lat) >= 2 else "")),
    ]
    return {"stem": f"A line has the equation {m(std(A, B, C))}.", "parts": parts, "figure": None, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# LF3.f (textbook Activity 5): which graph matches a point-slope equation?
# --------------------------------------------------------------------------
def which_graph(rng, fname_tag):
    while True:
        p, q = rng.choice([1, 2, 3]), rng.choice([2, 3, 4, 5])
        if p == q:
            continue
        mm = Fr(p, q) * rng.choice([1, -1])
        P = (-rng.choice([1, 2, 3, 4]), -rng.choice([1, 2, 3, 4]))
        cands = {"correct": (mm, P), "sign": (-mm, P), "recip": (1 / mm, P), "point": (mm, (-P[0], -P[1]))}
        ok = True; pts = {}
        for k, (s, A) in cands.items():
            try:
                B, _, _ = second_point(A, s)
            except RuntimeError:
                ok = False; break
            pts[k] = (s, A, B)
        if ok:
            break
    order = list(pts); rng.shuffle(order)
    letters = "ABCD"
    figs = []
    for i, k in enumerate(order):
        s, A, B = pts[k]
        bb = Fr(A[1]) - s * A[0]
        assert on_line(s, bb, A) and on_line(s, bb, B)
        f = draw([{"m": s, "b": bb, "dots": [A, B]}], f"{fname_tag}-{letters[i]}", f"Choice {letters[i]}")
        f["label"] = f"Choice {letters[i]}"
        f["alt"] = (f"Choice {letters[i]}: a straight line that {direction(s)} from left to right, with filled dots at {pt(A)} and {pt(B)}. {grid_note()}")
        figs.append(f)
    right = letters[order.index("correct")]
    why = {"sign": "has the opposite slope", "recip": "uses the reciprocal of the slope (run over rise)",
           "point": f"passes through {m(pt((-P[0], -P[1])))}: the signs of the point were read as written instead of reversed"}
    others = "; ".join(f"{letters[order.index(k)]} {why[k]}" for k in ("sign", "recip", "point"))
    s, A, B = pts["correct"]
    ans = (f"{right}. The equation shows the point {m(pt(P))} and slope {m(fr(mm))}. Choice {right} passes through {m(pt(P))} and "
           f"{m(pt(B))}, a rise of {m(fr(B[1] - A[1]))} over a run of {m(fr(B[0] - A[0]))}. The others: {others}.")
    return {"stem": f"Which graph shows the line {m(ps(mm, P))}?", "parts": [("", ans)], "figure": None, "figures": figs}


# --------------------------------------------------------------------------
# Spot the Slip: moving up for a negative slope
# --------------------------------------------------------------------------
def slip_negative_slope(rng, fname_tag):
    while True:
        p, q = rng.choice([1, 2, 3]), rng.choice([2, 3, 4])
        if p == q or Fr(p, q).denominator == 1:
            continue
        mm = -Fr(p, q); b = rng.choice(range(-3, 4))
        P = (Fr(0), Fr(b)); Qw = (Fr(q), Fr(b + p)); Qr = (Fr(q), Fr(b - p))
        if in_window(Qw) and in_window(Qr):
            break
    assert on_line(mm, b, Qr) and not on_line(mm, b, Qw)
    wrong_m = Fr(p, q)
    sfig = draw([{"m": wrong_m, "b": b, "dots": [P, Qw]}], f"{fname_tag}-student", "Student's graph")
    sfig["label"] = "The student's graph"
    sfig["alt"] = (f"The student's graph: a straight line that rises from left to right, with filled dots at {pt(P)} and {pt(Qw)}. {grid_note()}")
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>“The {m('y')}-intercept is {m(pt(P))}. The slope is {m(fr(mm))}, so I moved up {m(p)} and right {m(q)} "
            f"to {m(pt(Qw))}. Then I drew the line through the two points.”</p></div>")
    fig = answer_fig([{"m": mm, "b": b, "dots": [P, Qr]}], fname_tag, "Answer graph for part (b)", "Answer graph for part (b): " + line_alt(P, Qr, mm)[14:])
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"The slope {m(fr(mm))} is negative, so the rise is {m(-p)}: moving right {m(q)} means moving <em>down</em> {m(p)}, not up. "
         f"The student's line rises, but a line with a negative slope falls from left to right. (The {m('y')}-intercept is correct.)"),
        ("Give a valid second point and describe the correct graph.",
         f"From {m(pt(P))}, move right {m(q)} and down {m(p)} to {m(pt(Qr))} (or left {m(q)} and up {m(p)} to {m(pt((-q, b + p)))}). "
         + line_key(P, Qr, mm)),
    ]
    return {"stem": f"A student was asked: <em>Graph the line {m(si(mm, b))}.</em>{work}", "parts": parts,
            "figure": sfig, "answer_figures": [fig]}


# --------------------------------------------------------------------------
# Bridge: area under a velocity line is distance (the integral)
# --------------------------------------------------------------------------
def velocity_area_bridge(rng, fname_tag):
    a = rng.choice([2, 4]); v0 = rng.choice([1, 2, 3, 4]); T = rng.choice([4, 5])
    vT = v0 + a * T
    area = Fr((v0 + vT) * T, 2)
    assert area == v0 * T + Fr(a * T * T, 2)
    fig, ax = plt.subplots(figsize=(4.6, 4.2), dpi=200)
    ax.set_xlim(-0.3, T + 1.3); ax.set_ylim(-0.5, vT + 1.3)
    ax.set_xticks(range(0, T + 2)); ax.set_yticks(range(0, vT + 2, 2 if vT > 12 else 1))
    ax.grid(True, color=GRID, linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.fill_between([0, T], [v0, vT], color="#9dbbe8", alpha=0.6, hatch="//", edgecolor=BLUE, linewidth=0)
    ax.plot([0, 0, T, T], [v0, 0, 0, vT], color="#1a3d8f", linewidth=1.6)  # trapezoid outline, >= 3:1 (WCAG 1.4.11)
    ax.plot([0, T], [v0, vT], color=BLUE, linewidth=2.4)
    ax.plot([0, T], [v0, vT], "o", color=BLUE, markersize=7)
    ax.set_xlabel("t (seconds)", fontsize=11); ax.set_ylabel("v (meters per second)", fontsize=11)
    ax.set_title("Answer graph", fontsize=12)
    f = _save(fig, fname_tag, "ch1")
    f["label"] = "Answer graph"
    f["alt"] = (f"Answer graph: the line segment from (0, {v0}) to ({T}, {vT}), with filled dots at both ends, on axes labeled t in seconds "
                f"and v in meters per second. The region under the segment and above the t-axis, from t = 0 to t = {T}, is shaded with "
                f"diagonal hatching; it is a trapezoid with parallel vertical sides of lengths {v0} and {vT} and width {T}.")
    parts = [
        (f"Graph {m('v(t)')} for {m(f'0 \\le t \\le {T}')} by plotting its two endpoints and drawing only the segment between them. (If you cannot draw, name the endpoints and describe the segment that joins them.) (Let the horizontal axis show {m('t')} from {m(0)} to {m(T + 1)} and the vertical axis show {m('v')} from {m(0)} to {m(vT + 1)}.)",
         f"{m(pt((0, v0)))}, the {m('v')}-intercept (the starting velocity), and {m(pt((T, vT)))}, since {m(f'v({T}) = {a}({T}) + {v0} = {vT}')}. "
         f"The graph is the segment between them (slope {m(a)}: the velocity grows by {m(a)} meters per second each second)."),
        (f"Shade the region under the graph and above the {m('t')}-axis, from {m('t = 0')} to {m(f't = {T}')}. (If you cannot shade, name the region's four corners.) It is a trapezoid. Find its area.",
         f"The corners are {m(pt((0, 0)))}, {m(pt((T, 0)))}, {m(pt((T, vT)))} and {m(pt((0, v0)))}. Area "
         + m(r"\dfrac{" + f"{v0} + {vT}" + r"}{2}\cdot " + f"{T} = {num(area)}") + "."),
        ("The height of the region is in meters per second, and its width is in seconds. What are the units of the area, and what do you think the area tells you about the object?",
         f"(meters per second)(seconds) = meters. The area, {m(num(area))} meters, is the distance the object travels in the first {m(T)} seconds. "
         f"When velocity stays positive, as here, the area under its graph is the distance traveled. Calculus calls this area an <em>integral</em>, "
         f"and it works even when the graph is curved."),
    ]
    return {"stem": f"An object moves in a straight line with velocity {m(f'v(t) = {a}t + {v0}')} meters per second, {m('t')} seconds after it starts.",
            "parts": parts, "figure": None, "answer_figures": [f],
            "bridge_note": "When velocity stays positive, the area under its graph is distance traveled; calculus calls this area an integral."}


TEMPLATES = {
    "two_points_graph": two_points_graph,
    "slope_intercept_graph": slope_intercept_graph,
    "horizontal_vertical_graph": horizontal_vertical_graph,
    "equation_forms_graph": equation_forms_graph,
    "point_and_x_intercept": point_and_x_intercept,
    "two_intercepts": two_intercepts,
    "graph_point_slope": graph_point_slope,
    "vertical_horizontal_through": vertical_horizontal_through,
    "fractional_intercepts": fractional_intercepts,
    "which_graph": which_graph,
    "slip_negative_slope": slip_negative_slope,
    "velocity_area_bridge": velocity_area_bridge,
}
