"""FN4 Transformations of Functions: templates. Item-type IDs refer to blueprints/ch1.md.

CheckIt FN4: f is one of sqrt(4 - x^2), 4 - x^2, 4 - |x| on [-2, 2], possibly negated; g = ±f(x ± b) ± c with b, c in 1..5.
Its answer lists the horizontal shift, then the reflection, then the vertical shift.
Every point map (u, v) -> (u + H, A v + K) for g(x) = A f(x - H) + K is computed exactly and checked against g's formula.
Function names never use h for a function (h may not appear as a function name; CONVENTIONS.md).
"""
from fractions import Fraction as Fr

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

from common import x, m, num, _save, plot_polyline

BLUE, RED, GRID, AXIS = "#1f4fbf", "#b3261e", "#767676", "#333333"


def ex(v):
    """Exact TeX number: -3/2 -> -\\tfrac{3}{2}."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def P(p):
    """(a, b) as TeX with exact numbers."""
    return f"({ex(p[0])}, {ex(p[1])})"


def words(v):
    """Plain-text number for alt text: -3 -> -3, 1/2 -> 1/2."""
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def PW(p):
    return f"({words(p[0])}, {words(p[1])})"


# --------------------------------------------------------------------------
# Drawing
# --------------------------------------------------------------------------
def draw(curves, dots, fname, title, window):
    """curves: list of (xs, ys) float arrays; dots: closed points; window = (xlo, xhi, ylo, yhi), integers."""
    xlo, xhi, ylo, yhi = window
    ratio = (yhi - ylo) / (xhi - xlo)
    fig, ax = plt.subplots(figsize=(4.6, 4.6 * min(max(ratio, 0.6), 2.2)), dpi=200)
    ax.set_xlim(xlo, xhi); ax.set_ylim(ylo, yhi)
    ax.set_aspect("equal")
    ax.set_xticks(range(xlo, xhi + 1)); ax.set_yticks(range(ylo, yhi + 1))
    ax.grid(True, color=GRID, linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_position("zero") if xlo < 0 < xhi else ax.spines["left"].set_position(("data", xlo))
    ax.spines["bottom"].set_position("zero") if ylo < 0 < yhi else ax.spines["bottom"].set_position(("data", ylo))
    ax.tick_params(labelsize=8)
    for xs, ys in curves:
        ax.plot(xs, ys, color=BLUE, linewidth=2.4, zorder=3)
    for px, py in dots:
        ax.plot([float(px)], [float(py)], "o", color=BLUE, markersize=6.5, zorder=5)
    ax.set_title(title, fontsize=12)
    f = _save(fig, fname, "ch1")
    f["window"] = window
    return f


def window_for(points, pad=1):
    xs = [float(p[0]) for p in points] + [0]
    ys = [float(p[1]) for p in points] + [0]
    return (int(np.floor(min(xs))) - pad, int(np.ceil(max(xs))) + pad, int(np.floor(min(ys))) - pad, int(np.ceil(max(ys))) + pad)


def grid_words(w):
    return f"Grid lines are 1 unit apart; the view runs from x = {w[0]} to {w[1]} and y = {w[2]} to {w[3]}."


# --------------------------------------------------------------------------
# CheckIt's three parent shapes on [-2, 2], with a sign
# --------------------------------------------------------------------------
SHAPES = {
    "semicircle": (lambda t: np.sqrt(np.clip(4 - t ** 2, 0, None)), lambda u: sp.sqrt(4 - u ** 2), r"\sqrt{4 - x^2}"),
    "parabola": (lambda t: 4 - t ** 2, lambda u: 4 - u ** 2, r"4 - x^2"),
    "tent": (lambda t: 4 - np.abs(t), lambda u: 4 - sp.Abs(u), r"4 - |x|"),
}
KEY_X = {"semicircle": [-2, 0, 2], "parabola": [-2, -1, 0, 1, 2], "tent": [-2, 0, 2]}


def shape_points(shape, sign):
    fs = SHAPES[shape][1]
    return [(Fr(u), sign * Fr(int(fs(sp.Integer(u))))) for u in KEY_X[shape]]


def describe_shape(shape, sign, pts, name):
    ends = f"{PW(pts[0])} and {PW(pts[-1])}"
    if shape == "semicircle":
        kind = "an upper half-circle" if sign > 0 else "a lower half-circle"
        extreme = f"its {'highest' if sign > 0 else 'lowest'} point is {PW(pts[1])}"
    elif shape == "parabola":
        kind = f"a piece of a parabola that opens {'downward' if sign > 0 else 'upward'}"
        extreme = f"it passes through {PW(pts[1])}, {PW(pts[2])} and {PW(pts[3])}, with {'highest' if sign > 0 else 'lowest'} point {PW(pts[2])}"
    else:
        kind = f"two line segments forming a{' tent (an upside-down V)' if sign > 0 else ' V'}"
        extreme = f"the segments meet at {PW(pts[1])}"
    return f"Graph of {name}: {kind} with closed endpoints {ends}; {extreme}."


def key_table(fig, pts, name):
    fig["table"] = [(num(u), num(v)) for u, v in pts]
    fig["table_headers"] = [r"\(x\)", f"\\({name}(x)\\)"]
    fig["table_caption"] = f"Key points on the graph of \\({name}\\)"
    fig["table_toggle"] = f"Key points of \\({name}\\)"


def shape_curve(shape, sign, H=0, A=1, K=0):
    """xs, ys for A*sign*f(x - H) + K over the shifted domain."""
    t = np.linspace(-2, 2, 400)
    return t + H, A * sign * SHAPES[shape][0](t) + K


# --------------------------------------------------------------------------
# FN4 (floor): CheckIt, describe the sequence and sketch g = ±f(x ± b) ± c
# --------------------------------------------------------------------------
def _checkit(rng, fname_tag, shape, sign):
    fname, gname = rng.sample(["f", "g", "p"], 2)
    b, c = rng.choice(range(1, 6)), rng.choice(range(1, 6))
    left = rng.choice([True, False]); up = rng.choice([True, False]); flip = rng.choice([True, False])
    H = -b if left else b
    A = -1 if flip else 1
    K = c if up else -c
    g_tex = f"{'-' if flip else ''}{fname}(x {'+' if left else '-'} {b}) {'+' if up else '-'} {c}"
    pts = shape_points(shape, sign)
    gpts = [(u + H, A * v + K) for u, v in pts]
    # check the map against g's formula
    fs = SHAPES[shape][1]
    for (u, v), (gu, gv) in zip(pts, gpts):
        assert A * sign * fs(sp.Integer(int(gu - H))) + K == gv
    # a neutral window, symmetric about the origin, so empty grid space doesn't hint at the shift's direction
    M = max(max(abs(float(p[0])), abs(float(p[1]))) for p in pts + gpts) + 1
    M = int(np.ceil(M))
    wf = (-M, M, -M, M)
    fig_f = draw([shape_curve(shape, sign)], [pts[0], pts[-1]], f"fn4-{fname_tag}-f", f"Graph of {fname}", wf)
    fig_f["alt"] = describe_shape(shape, sign, pts, fname) + " " + grid_words(wf) + " A table of key points is available below it."
    key_table(fig_f, pts, fname)
    fig_g = draw([shape_curve(shape, sign, H, A, K)], [gpts[0], gpts[-1]], f"fn4-{fname_tag}-g", f"Graph of {gname}", wf)
    fig_g["label"] = "Answer graph for part (b)"
    gshape_sign = sign * A
    gpts_sorted = gpts if A > 0 else gpts  # x order unchanged by a vertical reflection
    fig_g["alt"] = (describe_shape(shape, gshape_sign, gpts_sorted, gname) + " " + grid_words(wf))
    seq = join_moves([f"shifted {'left' if left else 'right'} by {m(b)}"] + ([f"reflected across the {m('x')}-axis"] if flip else [])
                     + [f"shifted {'up' if up else 'down'} by {m(c)}"])
    parts = [
        (f"Describe how the graph of {m(f'{gname}(x)')} is related to the graph of {m(f'{fname}(x)')}. Be sure to explicitly state the sequence of transformations.",
         f"To produce {m(f'{gname}(x)')}, the graph of {m(f'{fname}(x)')} is {seq}."
         + (" (The sideways shift may come anywhere in the sequence; the reflection must come before the vertical shift.)" if flip
            else " (The two shifts may come in either order.)")),
        (f"Sketch a graph of {m(f'{gname}(x)')}.",
         f"Move each key point: {m('(u, v)')} goes to {m(f'(u {chr(43) if H > 0 else chr(45)} {abs(H)}, ' + ('-v' if flip else 'v') + f' {chr(43) if up else chr(45)} {c})')}. "
         + ", ".join(f"{m(P(p))} goes to {m(P(q))}" for p, q in zip(pts, gpts)) + ". Draw the same shape through the new points."),
    ]
    return {"stem": f"Let {m(f'{fname}(x)')} be the function given by the graph below. Let {m(f'{gname}(x) = {g_tex}')}.",
            "parts": parts, "figures": [fig_f], "answer_figures": [fig_g], "table_free": True}


def checkit_semicircle(rng, fname_tag):
    return _checkit(rng, fname_tag, "semicircle", 1)


def checkit_parabola(rng, fname_tag):
    return _checkit(rng, fname_tag, "parabola", 1)


def checkit_tent(rng, fname_tag):
    return _checkit(rng, fname_tag, "tent", 1)


def checkit_upside_down(rng, fname_tag):
    return _checkit(rng, fname_tag, rng.choice(["semicircle", "tent"]), -1)


# --------------------------------------------------------------------------
# FN4.a + FN4.b (Q3 1.8a, Mid 4A): formula -> words, words -> formula, with stretches
# --------------------------------------------------------------------------
PARENTS = {"x^2": (lambda u: u ** 2, "x^2", "({})^2"), "|x|": (lambda u: sp.Abs(u), "|x|", "|{}|"),
           "sqrt": (lambda u: sp.sqrt(u), r"\sqrt{x}", r"\sqrt{{{}}}"), "x^3": (lambda u: u ** 3, "x^3", "({})^3")}


def inner(H):
    return "x" if H == 0 else (f"x - {H}" if H > 0 else f"x + {-H}")


def coef_tex(A):
    A = Fr(A)
    if A == 1:
        return ""
    if A == -1:
        return "-"
    mag = num(abs(A)) if A.denominator == 1 else rf"\tfrac{{{abs(A.numerator)}}}{{{A.denominator}}}"
    return ("-" if A < 0 else "") + mag


def formula(parent, A, H, K, neg_inside=False):
    fn, base, pat = PARENTS[parent]
    ins = inner(H)
    if neg_inside:
        ins = "-x" if H == 0 else f"-({ins})"
    body = base if ins == "x" else pat.format(ins)
    s = f"{coef_tex(A)}{body}"
    if K:
        s += f" + {K}" if K > 0 else f" - {-K}"
    return s


def join_moves(out):
    if len(out) == 1:
        return out[0]
    if len(out) == 2:
        return f"{out[0]} and then {out[1]}"
    return ", ".join(out[:-1]) + f", and then {out[-1]}"


def moves_words(A, H, K, neg_inside=False):
    """CheckIt's phrasing: shifted right by 2, vertically stretched by a factor of 3, reflected across the x-axis, and then shifted down by 1."""
    out = []
    if H:
        out.append(f"shifted {'right' if H > 0 else 'left'} by {m(abs(H))}")
    if neg_inside:
        out.append(f"reflected across the {m('y')}-axis")
    if abs(A) != 1:
        out.append(f"vertically {'stretched' if abs(A) > 1 else 'compressed'} by a factor of {m(coef_tex(abs(Fr(A))))}")
    if A < 0:
        out.append(f"reflected across the {m('x')}-axis")
    if K:
        out.append(f"shifted {'up' if K > 0 else 'down'} by {m(abs(K))}")
    return join_moves(out)


def formula_words(rng):
    p1, p2 = rng.sample(["x^2", "|x|", "sqrt", "x^3"], 2)
    A1 = rng.choice([-3, -2, 2, 3]); H1 = rng.choice([-4, -3, 2, 5]); K1 = rng.choice([-5, -1, 3, 4])
    A2 = rng.choice([-2, -1, Fr(1, 2), 3]); H2 = rng.choice([-2, 1, 3]); K2 = rng.choice([-4, -2, 1, 6])
    f1, base1, _ = PARENTS[p1]
    g1 = formula(p1, A1, H1, K1)
    g2 = formula(p2, A2, H2, K2)
    # a point on the first parent and where it goes
    u0 = {"x^2": 1, "|x|": -2, "sqrt": 4, "x^3": -1}[p1]
    v0 = f1(sp.Integer(u0))
    gu, gv = u0 + H1, A1 * v0 + K1
    gexpr = A1 * f1(x - H1) + K1
    assert gexpr.subs(x, gu) == gv
    words2 = moves_words(A2, H2, K2)
    parts = [
        (f"Describe the transformations that take {m(f'f(x) = {base1}')} to {m(f'g(x) = {g1}')}, in order.",
         "The graph is " + moves_words(A1, H1, K1) + ". (The sideways shift may come anywhere in the list, and the stretch and reflection in either order; both must come before the vertical shift.)"),
        (f"The point {m(P((u0, v0)))} is on the graph of {m('f')}. Where does it move under the transformations in part (a)?",
         f"{m(P((gu, gv)))}: the input moves by {m(H1)} and the output becomes {m(f'{A1}({v0}) {chr(43) if K1 > 0 else chr(45)} {abs(K1)} = {gv}')}."),
        (f"The graph of {m(f'p(x) = {PARENTS[p2][1]}')} is {words2}. Write a formula for the new function {m('q(x)')}.",
         m(f"q(x) = {g2}") + "."),
    ]
    return {"stem": "Use the parent functions to answer each part.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN4.c (Q3 1.8b, Mid 4B): sketch A f(x - H) + K from a piecewise-linear graph
# --------------------------------------------------------------------------
def sketch_polyline(rng, fname_tag):
    while True:
        xs = [-4, -2, 0, 2, 3]
        ys = [rng.choice(range(-2, 3)) for _ in xs]
        if len(set(ys)) >= 3 and ys[0] != ys[1]:
            break
    F = list(zip(xs, ys))
    A = rng.choice([2, -1, -2]); H = rng.choice([-3, -2, 1, 2, 3]); K = rng.choice([-3, -2, 1, 3])
    G = [(Fr(u + H), Fr(A * v + K)) for u, v in F]
    fig_f = plot_polyline(F, "f", f"fn4-{fname_tag}-f")
    w = window_for(G)
    t = [p[0] for p in G]
    fig_g = draw([([float(a) for a in t], [float(p[1]) for p in G])], [G[0], G[-1]], f"fn4-{fname_tag}-g", "Graph of g", w)
    fig_g["label"] = "Answer graph for part (b)"
    fig_g["alt"] = ("Graph of g: connected line segments joining the points " + ", ".join(PW(p) for p in G)
                    + ", with closed dots at both ends. " + grid_words(w))
    gtex = formula_shape("f", A, H, K)
    parts = [
        (f"Describe the transformations, in order.", "The graph of " + m('f') + " is " + moves_words(A, H, K)
         + ". (The stretch and the reflection may come in either order; both come before the vertical shift.)"),
        (f"Sketch the graph of {m('g')}. Give the images of the five points where the segments of {m('f')} meet or end.",
         f"Each of the five points {m('(u, v)')} goes to {m(f'(u {chr(43) if H > 0 else chr(45)} {abs(H)}, {coef_tex(A)}v {chr(43) if K > 0 else chr(45)} {abs(K)})')}: "
         + ", ".join(f"{m(P((u, v)))} goes to {m(P(q))}" for (u, v), q in zip(F, G)) + ". Connect them in order."),
        (f"What are the domain and range of {m('g')}?",
         f"Domain {m(f'[{num(G[0][0])}, {num(G[-1][0])}]')}; range {m(f'[{num(min(p[1] for p in G))}, {num(max(p[1] for p in G))}]')}."),
    ]
    # check with the formula at every vertex
    for (u, v), (gu, gv) in zip(F, G):
        assert A * v + K == gv and u + H == gu
    return {"stem": f"The function {m('f')} is graphed below. Let {m(f'g(x) = {gtex}')}.", "parts": parts, "figures": [fig_f], "answer_figures": [fig_g]}


def formula_shape(name, A, H, K):
    coef = "" if A == 1 else ("-" if A == -1 else str(A))
    s = f"{coef}{name}({inner(H)})"
    if K:
        s += f" + {K}" if K > 0 else f" - {-K}"
    return s


# --------------------------------------------------------------------------
# FN4 (textbook Activities 6, 11, 13): where does a point go?
# --------------------------------------------------------------------------
def point_moves(rng):
    u = rng.choice([-4, -2, 2, 4, 6]); v = rng.choice([-5, -3, 2, 4, 6])
    b = rng.choice([2, 3]); c = rng.choice([1, 4, 5]); k = rng.choice([2, 3])
    cases = [
        (f"f(x + {b}) - {c}", (u - b, v - c), f"Solve {m(f'x + {b} = {u}')}: {m(f'x = {u - b}')}. The output drops by {m(c)}."),
        (f"-f(x) + {c}", (u, -v + c), f"The input stays; the output becomes {m(f'-({v}) + {c} = {-v + c}')}."),
        (f"{k}f(x)", (u, k * v), f"The input stays; the output is multiplied by {m(k)}."),
        (f"f({k}x)", (Fr(u, k), v), f"Solve {m(f'{k}x = {u}')}: {m(f'x = {num(Fr(u, k))}')}. The output stays. (A common slip is multiplying by {m(k)}.)"),
        (f"f(-x)", (-u, v), f"Solve {m(f'-x = {u}')}: {m(f'x = {-u}')}. The output stays."),
    ]
    # check each map with a concrete f that passes through (u, v)
    tf = sp.Function("F")
    for expr, (nu, nv), _ in cases:
        e = sp.sympify(expr.replace("f(", "F(").replace(f"{k}F", f"{k}*F").replace(f"F({k}x)", f"F({k}*x)"), locals={"F": tf, "x": x})
        # evaluate at the claimed input: the argument of F must be u, and the result must use v
        args = [a for a in e.atoms(sp.Function) if a.func == tf]
        assert all(sp.simplify(a.args[0].subs(x, nu) - u) == 0 for a in args)
        assert sp.simplify(e.subs(x, nu).subs(tf(u), v) - nv) == 0
    parts = [(f"{m(expr)}", f"{m(P(q))}. {why}") for expr, q, why in cases]
    return {"stem": f"The point {m(P((u, v)))} is on the graph of {m('f(x)')}. Find the point it moves to on the graph of each function.",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN4 (textbook Activity 15): identify the parent and write the formula from a graph
# --------------------------------------------------------------------------
def parabola_from_graph(rng, fname_tag):
    A = rng.choice([1, -1, 2, -2]); H = rng.choice([-3, -2, 1, 2, 3]); K = rng.choice([-4, -3, -1, 2, 3])
    pts = [(Fr(H + d), Fr(A * d * d + K)) for d in (-2, -1, 0, 1, 2)]
    w = window_for(pts)
    w = (w[0] - 2, w[1] + 2, w[2], w[3])  # wider, so the curve stays clear of the y-axis labels
    t = np.linspace(w[0], w[1], 400)
    fig = draw([(t, A * (t - H) ** 2 + K)], [], f"fn4-{fname_tag}-g", "Graph of g", w)
    fig["alt"] = (f"Graph of g: a {'U-shaped curve opening upward' if A > 0 else 'curve shaped like an upside-down U, opening downward'} with "
                  f"{'lowest' if A > 0 else 'highest'} point {PW(pts[2])}, passing through {PW(pts[1])} and {PW(pts[3])}, and through {PW(pts[0])} and {PW(pts[4])}. "
                  f"Both sides continue past the {'top' if A > 0 else 'bottom'} edge of the grid; no endpoints are shown. " + grid_words(w)
                  + " A table of key points is available below it.")
    key_table(fig, pts, "g")
    g = A * (x - H) ** 2 + K
    for p in pts:
        assert g.subs(x, p[0]) == p[1]
    parts = [
        ("Identify the parent function.", f"{m('f(x) = x^2')}: the graph is a parabola."),
        (f"Describe the moves that take the parent graph to the graph of {m('g')}.",
         "The graph of " + m('x^2') + " is " + moves_words(A, H, K) + f". The vertex moves from {m('(0, 0)')} to {m(P(pts[2]))}"
         + ("." if A == 1 else f"; one unit from the vertex the height changes by {m(A)} instead of {m(1)}"
            + (f", so the vertical stretch factor is {m(abs(A))}." if abs(A) != 1 else ", so the graph is reflected.")) ),
        (f"Write a formula for {m('g')}.", m(f"g(x) = {formula('x^2', A, H, K)}") + "."),
    ]
    return {"stem": f"The function {m('g')}, graphed below, is a transformation of a parent function.", "parts": parts, "figures": [fig]}


# --------------------------------------------------------------------------
# FN4 (textbook note after Activity 9; extension): order matters
# --------------------------------------------------------------------------
def order_matters(rng):
    u = rng.choice([-3, 1, 2, 5]); v = rng.choice([-2, 3, 4, 6]); c = rng.choice([2, 3, 5]); k = rng.choice([2, 3]); b = rng.choice([2, 4, 6])
    p1 = (u, -v + c); p2 = (u, -(v + c))
    nu = Fr(u - b, k)  # f(kx + b): kx + b = u gives x = (u - b)/k
    assert p1 != p2
    parts = [
        (f"Where does the point go on the graph of {m(f'-f(x) + {c}')}?", f"{m(P(p1))}: reflect first, {m(f'-({v}) = {-v}')}, then add {m(c)}."),
        (f"Where does it go on the graph of {m(f'-(f(x) + {c})')}?", f"{m(P(p2))}: add {m(c)} first, {m(f'{v} + {c} = {v + c}')}, then reflect."),
        (f"Where does it go on the graph of {m(f'f({k}x + {b})')}? Hint: {m(f'{k}x + {b} = {k}(x + {ex(Fr(b, k))})')}.",
         f"Solve {m(f'{k}x + {b} = {u}')}: {m(f'x = {ex(nu)}')}, so {m(P((nu, v)))}. Read as {m(f'f({k}(x + {ex(Fr(b, k))}))')}: "
         f"horizontally compressed by a factor of {m(ex(Fr(1, k)))}, and then shifted left by {m(ex(Fr(b, k)))}. "
         f"Or shift left by {m(b)} first, and then compress."),
    ]
    return {"stem": f"The point {m(P((u, v)))} is on the graph of {m('f(x)')}. The order of the steps matters.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN4 (textbook Activity 14): a square-root graph with a reflection, stretch and shift
# --------------------------------------------------------------------------
def sqrt_transform(rng):
    A = rng.choice([2, 3, -2]); K = rng.choice([-3, 1, 2]); H = rng.choice([0, 1, -2]); neg = rng.choice([True, False])
    g_tex = formula("sqrt", A, H, K, neg_inside=neg)
    pts = [(0, 0), (1, 1), (4, 2)]
    # (u, v) -> (s*u + H, A v + K), where s = -1 for a y-axis reflection applied before the shift: g(x) = A sqrt(-(x - H)) + K
    s = -1 if neg else 1
    gp = [(s * u + H, A * v + K) for u, v in pts]
    g = A * sp.sqrt(s * (x - H)) + K
    for (gu, gv) in gp:
        assert g.subs(x, gu) == gv
    dom = f"(-\\infty, {H}]" if neg else f"[{H}, \\infty)"
    rng_ = f"[{K}, \\infty)" if A > 0 else f"(-\\infty, {K}]"
    moves = []
    if neg:
        moves.append(f"reflected across the {m('y')}-axis")
    if H:
        moves.append(f"shifted {'right' if H > 0 else 'left'} by {m(abs(H))}")
    moves.append(f"vertically stretched by a factor of {m(abs(A))}")
    if A < 0:
        moves.append(f"reflected across the {m('x')}-axis")
    moves.append(f"shifted {'up' if K > 0 else 'down'} by {m(abs(K))}")
    parts = [
        ("Identify the parent function and describe the moves.", f"Parent {m('f(x) = \\sqrt{x}')}. The graph is " + join_moves(moves) + "."
         + (f" (Shifting {'left' if H > 0 else 'right'} by {m(abs(H))} first and then reflecting across the {m('y')}-axis also works.)" if neg and H else "")),
        (f"The parent graph passes through {m('(0, 0)')}, {m('(1, 1)')} and {m('(4, 2)')}. Where do these points go?",
         ", ".join(f"{m(P(p))} goes to {m(P(q))}" for p, q in zip(pts, gp)) + "."),
        (f"What are the domain and range of {m('g')}?", f"Domain {m(dom)}; range {m(rng_)}."),
    ]
    return {"stem": f"Let {m(f'g(x) = {g_tex}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: the inside shift read in the wrong direction
# --------------------------------------------------------------------------
def slip_inside_shift(rng):
    b = rng.choice([2, 3, 4, 5]); c = rng.choice([1, 2, 3]); u = rng.choice([-1, 1, 2]); v = rng.choice([3, 4, 5])
    wrong = (u + b, v - c); right = (u - b, v - c)
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec; color: #1a1a1a;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>“The {m(f'+{b}')} shifts the graph right {m(b)}, and the {m(f'-{c}')} shifts it down {m(c)}. "
            f"So {m(P((u, v)))} goes to {m(P(wrong))}.”</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"{m(f'f(x + {b})')} shifts left {m(b)}, not right. Solve {m(f'x + {b} = {u}')} to get {m(f'x = {u - b}')}; the vertical shift is correct."),
        ("Give the correct point.", f"{m(P(right))}."),
    ]
    assert right[0] + b == u
    return {"stem": (f"The point {m(P((u, v)))} is on the graph of {m('f')}. A student was asked where it goes on the graph of "
                     f"{m(f'g(x) = f(x + {b}) - {c}')}.{work}"),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: how transformations change slopes (the chain rule, from inside numbers)
# --------------------------------------------------------------------------
def slope_bridge(rng):
    H = rng.choice([2, 3, 4]); K = rng.choice([1, 3, 5]); A = rng.choice([2, 3]); B = rng.choice([2, 3])
    u = 1  # f(x) = x^2 has slope 2 at (1, 1)
    s = 2
    parts = [
        (f"What is the slope of the tangent line to {m(f'g(x) = f(x - {H}) + {K}')} at {m(P((u + H, 1 + K)))}?",
         f"{m(s)}: shifting moves the graph without changing how steep it is."),
        (f"What is the slope of the tangent line to {m(f'p(x) = {A}f(x)')} at {m(P((u, A)))}?",
         f"{m(A * s)}: every rise is multiplied by {m(A)} while the runs stay the same."),
        (f"What is the slope of the tangent line to {m(f'q(x) = f({B}x)')} at {m(P((Fr(u, B), 1)))}?",
         f"{m(B * s)}: the graph is horizontally compressed by a factor of {m(ex(Fr(1, B)))}, so every run is divided by {m(B)}. "
         f"In calculus this is the chain rule: the derivative of {m(f'f({B}x)')} is {m(f'{B}f^\\prime({B}x)')}."),
    ]
    xx = sp.Symbol("xx")
    assert sp.diff((xx - H) ** 2 + K, xx).subs(xx, u + H) == s
    assert sp.diff(A * xx ** 2, xx).subs(xx, u) == A * s
    assert sp.diff((B * xx) ** 2, xx).subs(xx, sp.Rational(u, B)) == B * s
    return {"stem": f"Let {m('f(x) = x^2')}. The tangent line to its graph at {m('(1, 1)')} has slope {m(2)}.", "parts": parts, "figure": None,
            "bridge_note": "Chain rule preview: shifts keep slopes, a vertical stretch multiplies them, and an inside factor multiplies them too."}


TEMPLATES = {
    "checkit_semicircle": checkit_semicircle,
    "checkit_parabola": checkit_parabola,
    "checkit_tent": checkit_tent,
    "checkit_upside_down": checkit_upside_down,
    "formula_words": formula_words,
    "sketch_polyline": sketch_polyline,
    "point_moves": point_moves,
    "parabola_from_graph": parabola_from_graph,
    "order_matters": order_matters,
    "sqrt_transform": sqrt_transform,
    "slip_inside_shift": slip_inside_shift,
    "slope_bridge": slope_bridge,
}
