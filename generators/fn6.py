"""FN6 Inverse Functions: templates. Item-type IDs refer to blueprints/ch1.md.

CheckIt FN6 draws f(x) = (ax + b)/(cx + d) with a, b, c, d four different sizes from 1, 2, 3, 5, 7 (random signs),
or f(x) = (x + b)^r + a with r in 1/7, 1/5, 1/3, 3, 5, 7. Every inverse here is checked by composing both ways
in SymPy (real cube roots handled with sp.real_root). Function names never use h.
"""
from fractions import Fraction as Fr

import sympy as sp

from common import x, m, num, plot_polyline, html_table
from lf5 import money

y = sp.Symbol("y")


def lin(a, b, v="x"):
    """a v + b printed plainly: 3x - 5, -x + 2, 7."""
    out = ""
    if a:
        out = ("-" if a == -1 else "" if a == 1 else str(a)) + v
    if b:
        out += (f" + {b}" if b > 0 else f" - {-b}") if out else str(b)
    return out or "0"


def shift(v, b):
    """v + b with sign: x + 3, x - 2."""
    return f"{v} + {b}" if b > 0 else f"{v} - {-b}"


def fq(a, b):
    """a/b as TeX: 2, -\\frac{5}{3}."""
    return sp.latex(sp.Rational(a, b))


def terms(*pairs):
    """Signed sum of (coef, body) pairs: terms((3, 'xy'), (-2, 'y')) -> 3xy - 2y."""
    out = ""
    for c, body in pairs:
        if c == 0:
            continue
        mag = abs(c)
        core = ("" if (mag == 1 and body) else str(mag)) + body
        if not out:
            out = ("-" if c < 0 else "") + core
        else:
            out += (" - " if c < 0 else " + ") + core
    return out or "0"


def _abcd(rng):
    return rng.sample([rng.choice([-1, 1]) * n for n in [1, 2, 3, 5, 7]], 4)


def rational_inverse_steps(a, b, c, d, name):
    """Swap-and-solve for (ax+b)/(cx+d); returns (steps html, inverse tex, sympy inverse)."""
    inv = (-d * x + b) / (c * x - a)
    f = (a * x + b) / (c * x + d)
    assert sp.simplify(f.subs(x, inv) - x) == 0 and sp.simplify(inv.subs(x, f) - x) == 0
    inv_tex = rf"\dfrac{{{lin(-d, b)}}}{{{lin(c, -a)}}}"
    if c < 0:  # multiply top and bottom by -1 so the denominator leads with a plus
        inv_tex += rf" = \dfrac{{{lin(d, -b)}}}{{{lin(-c, a)}}}"
    assert sp.simplify((d * x - b) / (-c * x + a) - inv) == 0
    steps = (f"Swap: {m(rf'x = \dfrac{{{lin(a, b, 'y')}}}{{{lin(c, d, 'y')}}}')}. "
             f"Multiply by the denominator: {m(f'x({lin(c, d, chr(121))}) = {lin(a, b, chr(121))}')}. "
             f"Collect the {m('y')} terms: {m(terms((c, 'xy'), (-a, 'y')) + ' = ' + terms((-d, 'x'), (b, '')))}, "
             f"so {m('y(' + terms((c, 'x'), (-a, '')) + ') = ' + terms((-d, 'x'), (b, '')))}. "
             f"Divide: {m(f'{name}^{{-1}}(x) = {inv_tex}')}. "
             f"(Forms with the top and bottom both multiplied by {m(-1)} are also correct.)")
    return steps, inv_tex, inv


# --------------------------------------------------------------------------
# CheckIt FN6 (floor): fraction
# --------------------------------------------------------------------------
def _checkit_rational(rng, want_neg_c):
    while True:
        a, b, c, d = _abcd(rng)
        if (c < 0) == want_neg_c:
            break
    name = rng.choice(["f", "g", "p"])
    steps, inv_tex, inv = rational_inverse_steps(a, b, c, d, name)
    parts = [("", steps + f" Here {m(rf'x \ne {fq(a, c)}')}, since {m(name)} never outputs {m(fq(a, c))}.")]
    return {"stem": f"Find the inverse of the function {m(rf'{name}(x) = \dfrac{{{lin(a, b)}}}{{{lin(c, d)}}}')}.",
            "parts": parts, "figure": None}


def checkit_rational(rng):
    return _checkit_rational(rng, False)


def checkit_rational_neg(rng):
    return _checkit_rational(rng, True)


# --------------------------------------------------------------------------
# CheckIt FN6 (floor): odd power or odd root, (x + b)^r + a
# --------------------------------------------------------------------------
def _root_tex(k, inside):
    return rf"\sqrt[{k}]{{{inside}}}"


ORD = {3: "cube", 5: "fifth", 7: "seventh"}


def op(v):
    return f"add {m(v)}" if v > 0 else f"subtract {m(-v)}"


def _checkit_power(rng, root):
    a, b = rng.sample([rng.choice([-1, 1]) * n for n in [1, 2, 3, 5, 7]], 2)
    k = rng.choice([3, 5, 7])
    name = rng.choice(["f", "g", "p"])
    if root:   # f = (x+b)^(1/k) + a  ->  f^-1 = (x-a)^k - b
        f = sp.real_root(x + b, k) + a
        inv = (x - a) ** k - b
        f_tex = f"{_root_tex(k, shift('x', b))} {'+' if a > 0 else '-'} {abs(a)}"
        inv_tex = f"({shift('x', -a)})^{k} {'-' if b > 0 else '+'} {abs(b)}"
        steps = (f"The rule says: {op(b)}, take the {ORD[k]} root, then {op(a)}. Undo in reverse order: {op(-a)}, "
                 f"raise to the {ORD[k].replace('cube', 'third')} power, then {op(-b)}: {m(f'{name}^{{-1}}(x) = {inv_tex}')}.")
    else:      # f = (x+b)^k + a  ->  f^-1 = (x-a)^(1/k) - b
        f = (x + b) ** k + a
        inv = sp.real_root(x - a, k) - b
        f_tex = f"({shift('x', b)})^{k} {'+' if a > 0 else '-'} {abs(a)}"
        inv_tex = f"{_root_tex(k, shift('x', -a))} {'-' if b > 0 else '+'} {abs(b)}"
        steps = (f"The rule says: {op(b)}, raise to the {ORD[k].replace('cube', 'third')} power, then {op(a)}. Undo in reverse order: {op(-a)}, "
                 f"take the {ORD[k]} root, then {op(-b)}: {m(f'{name}^{{-1}}(x) = {inv_tex}')}, "
                 f"also written {m(f'({shift(chr(120), -a)})^{{1/{k}}} {chr(45) if b > 0 else chr(43)} {abs(b)}')}.")
    # check both compositions at inputs that keep every base real (odd roots are real for negatives too)
    for t in [-9, -2, 0, 3, 11]:
        assert sp.simplify(f.subs(x, inv.subs(x, t)) - t) == 0
        assert sp.simplify(inv.subs(x, f.subs(x, t)) - t) == 0
    return {"stem": f"Find the inverse of the function {m(f'{name}(x) = {f_tex}')}.",
            "parts": [("", steps)], "figure": None}


def checkit_power(rng):
    return _checkit_power(rng, root=False)


def checkit_root(rng):
    return _checkit_power(rng, root=True)


# --------------------------------------------------------------------------
# FN6.a + FN6.b (Q3 1.7a-b, Mid 6A): find a fraction's inverse, verify both ways, domains trade places
# --------------------------------------------------------------------------
def rational_verify(rng):
    while True:
        a, b, c, d = _abcd(rng)
        if c > 0 and a * d - b * c != 0:
            break
    steps, inv_tex, inv = rational_inverse_steps(a, b, c, d, "f")
    f = (a * x + b) / (c * x + d)
    ftex = rf"\dfrac{{{lin(a, b)}}}{{{lin(c, d)}}}"
    fg = sp.simplify(f.subs(x, inv)); gf = sp.simplify(inv.subs(x, f))
    assert fg == x and gf == x
    a_c, md_c = fq(a, c), fq(-d, c)
    K = b * c - a * d
    # after clearing denominators both compositions are (bc - ad)x / (bc - ad)
    assert sp.expand(a * (-d * x + b) + b * (c * x - a)) == K * x and sp.expand(c * (-d * x + b) + d * (c * x - a)) == K
    assert sp.expand(-d * (a * x + b) + b * (c * x + d)) == K * x and sp.expand(c * (a * x + b) - a * (c * x + d)) == K
    parts = [
        (f"Find {m('f^{-1}(x)')}.", steps),
        (f"Verify that {m('f(f^{-1}(x)) = x')}.",
         f"Substitute {m(rf'{inv_tex}')} into {m('f')}; multiplying the top and bottom by {m(lin(c, -a))} clears the small fractions, "
         f"and every term without {m('x')} cancels, leaving {m(f'\\dfrac{{{K}x}}{{{K}}} = x')} for {m(rf'x \\ne {a_c}')} (the domain of {m('f^{-1}')}, the function applied first)."),
        (f"Verify that {m('f^{-1}(f(x)) = x')}.",
         f"Substitute {m(ftex)} into {m('f^{-1}')} and multiply the top and bottom by {m(lin(c, d))}: "
         f"the result simplifies to {m(f'\\dfrac{{{K}x}}{{{K}}} = x')} for {m(rf'x \\ne {md_c}')} (the domain of {m('f')}, the function applied first)."),
        (f"State the domain of {m('f')} and the domain of {m('f^{-1}')}. How are they related to the ranges?",
         f"Domain of {m('f')}: {m(rf'(-\infty, {md_c}) \cup ({md_c}, \infty)')}. Domain of {m('f^{-1}')}: {m(rf'(-\infty, {a_c}) \cup ({a_c}, \infty)')}. "
         f"They trade places: the domain of {m('f')} is the range of {m('f^{-1}')}, and the domain of {m('f^{-1}')} is the range of {m('f')}."),
    ]
    return {"stem": f"Let {m(f'f(x) = {ftex}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN6.b: test a correct and an incorrect candidate inverse
# --------------------------------------------------------------------------
def candidates(rng):
    k = rng.choice([2, 3, 4, 5]); b = rng.choice([-7, -5, -3, 2, 4, 6])
    f = k * x ** 3 + b
    good = sp.real_root((x - b) / k, 3)
    bad = sp.real_root(x / k, 3) - b
    for t in [-5, 0, 2, 7]:
        assert sp.simplify(f.subs(x, good.subs(x, t)) - t) == 0 and sp.simplify(good.subs(x, f.subs(x, t)) - t) == 0
    t0 = 8 * k                        # q(8k) = 2 - b, an integer
    q0 = sp.simplify(bad.subs(x, t0))
    fq0 = sp.expand(f.subs(x, q0))
    assert q0 == 2 - b and fq0 != t0
    g_tex = rf"\sqrt[3]{{\dfrac{{{shift('x', -b)}}}{{{k}}}}}"
    q_tex = rf"\sqrt[3]{{\dfrac{{x}}{{{k}}}}} {'-' if b > 0 else '+'} {abs(b)}"
    f_tex = f"{k}x^3 {'+' if b > 0 else '-'} {abs(b)}"
    parts = [
        (f"Show that {m('g')} is the inverse of {m('f')} by finding {m('f(g(x))')} and {m('g(f(x))')}.",
         f"{m(rf'f(g(x)) = {k}\left(\sqrt[3]{{\dfrac{{{shift(chr(120), -b)}}}{{{k}}}}}\right)^3 ' + ('+' if b > 0 else '-') + f' {abs(b)} = ({shift(chr(120), -b)}) ' + ('+' if b > 0 else '-') + f' {abs(b)} = x')}. "
         f"{m(rf'g(f(x)) = \sqrt[3]{{\dfrac{{({f_tex}) ' + ('-' if b > 0 else '+') + rf' {abs(b)}}}{{{k}}}}} = \sqrt[3]{{x^3}} = x')}."),
        (f"Find {m(f'q({t0})')}, then {m(f'f(q({t0}))')}. What does this tell you about {m('q')}?",
         f"{m(rf'q({t0}) = \sqrt[3]{{8}} {chr(45) if b > 0 else chr(43)} {abs(b)} = {q0}')} and {m(f'f({q0}) = {fq0}')}, not {m(t0)}. "
         f"So {m('q')} is not the inverse: {m(f'f(q({t0}))')} would have to return {m(t0)}."),
        (f"What went wrong in {m('q')}?",
         f"{m('f')} cubes, multiplies by {m(k)}, then {'adds' if b > 0 else 'subtracts'} {m(abs(b))}. The inverse must undo the last step first "
         f"({'subtract' if b > 0 else 'add'} {m(abs(b))}), then divide by {m(k)}, then take the cube root. {m('q')} undoes the steps in the wrong order."),
    ]
    return {"stem": (f"Let {m(f'f(x) = {f_tex}')}. Two students propose inverses: {m(f'g(x) = {g_tex}')} and {m(f'q(x) = {q_tex}')}."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN6.c (Q3 1.7c): horizontal line test on two graphs; read an inverse value
# --------------------------------------------------------------------------
def _pl(points, t):
    t = Fr(t)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= t <= x1:
            return Fr(y0) + Fr(y1 - y0, x1 - x0) * (t - x0)


def horizontal_line_test(rng):
    while True:
        # f: increasing; g: rises then falls (or falls then rises)
        fy = sorted(rng.sample(range(-4, 5), 5))
        F = list(zip([-4, -2, 0, 2, 4], fy))      # spans of 2 keep every half-unit value a terminating decimal
        top = rng.choice([2, 3, 4])
        G = [(-4, rng.choice([-3, -2])), (-2, top), (2, rng.choice([-1, 0])), (4, rng.choice([1, 2]))]
        # a whole-number output that g reaches at two whole-number inputs
        pairs = {}
        for t in range(-4, 5):
            v = _pl(G, t)
            if v.denominator == 1:
                pairs.setdefault(v, []).append(t)
        def crossings(P, v):
            out = set()
            for (x0, y0), (x1, y1) in zip(P, P[1:]):
                if y0 != y1:
                    t = Fr(x0) + Fr(v - y0, y1 - y0) * (x1 - x0)
                    if x0 <= t <= x1:
                        out.add(t)
            return sorted(out)
        # every crossing of the line y = v lands on a whole-number input, and there are at least two
        twice = [v for v, ts in pairs.items() if len(ts) >= 2 and crossings(G, v) == sorted(Fr(t) for t in ts)
                 and all(v != py for _, py in G[1:-1])]  # never only touching a turning point
        fvals = [(t, _pl(F, t)) for t in range(-4, 5) if _pl(F, t).denominator == 1 and t not in (-4, 4)]
        if twice and fvals and len(set(fy)) == 5 and all((4 * _pl(P, t / 2)).denominator == 1 for P in (F, G) for t in range(-8, 9)):
            break
    yv = rng.choice(twice); ins = pairs[yv]
    t0, y0 = rng.choice(fvals)
    figs = [plot_polyline(F, "f", "fn6-graph-f"), plot_polyline(G, "g", "fn6-graph-g")]
    parts = [
        (f"Is {m('f')} one-to-one? Explain, using the horizontal line test or how the outputs change.",
         f"Yes. {m('f')} rises from left to right on its whole domain, so every horizontal line intersects its graph at most once."),
        (f"Is {m('g')} one-to-one? If not, give one output and two inputs that share it.",
         f"No. The horizontal line {m(f'y = {num(yv)}')} intersects the graph of {m('g')} at {', '.join(m(f'x = {t}') for t in ins)}: "
         + ", ".join(m(f'g({t}) = {num(yv)}') for t in ins) + "."),
        (f"Find {m(f'f^{{-1}}({num(y0)})')}.", f"{m(t0)}, because {m(f'f({t0}) = {num(y0)}')}: at height {m(num(y0))}, read across to the graph, then straight to the {m('x')}-axis to read {m(f'x = {t0}')}."),
        (f"On what interval of inputs could you restrict {m('g')} so that it has an inverse? Give one interval and explain.",
         f"Any interval where {m('g')} only rises or only falls, for example {m(f'[{G[1][0]}, {G[2][0]}]')}, where it falls from "
         f"{m(G[1][1])} to {m(G[2][1])}: each horizontal line then intersects it at most once. (Also accepted: {m(f'[{G[0][0]}, {G[1][0]}]')} or {m(f'[{G[2][0]}, {G[3][0]}]')}.)"),
    ]
    return {"stem": f"The functions {m('f')} and {m('g')} are graphed below.", "parts": parts, "figures": figs}


# --------------------------------------------------------------------------
# FN6.d (Mid 6B, corrected): a square with a restricted domain
# --------------------------------------------------------------------------
def restricted_square(rng):
    k = rng.choice([1, 2, 3, -2]); c = rng.choice([-4, -1, 2, 3])
    g = (x - k) ** 2 + c
    inv = sp.sqrt(x - c) + k
    t = k + rng.choice([2, 3])
    assert sp.simplify(inv.subs(x, g.subs(x, t)) - t) == 0
    for s in [c, c + 1, c + 4, c + 9]:
        assert sp.simplify(g.subs(x, inv.subs(x, s)) - s) == 0
    g_tex = f"({shift('x', -k)})^2 {'+' if c > 0 else '-'} {abs(c)}"
    inv_tex = rf"\sqrt{{{shift('x', -c)}}} {'+' if k > 0 else '-'} {abs(k)}"
    parts = [
        (f"Without the restriction, {m('g')} is not one-to-one. Give two inputs with the same output.",
         f"Without the restriction, the quadratic {m(g_tex)} gives {m(g.subs(x, k + 1))} at both {m(f'x = {k - 1}')} and {m(f'x = {k + 1}')}: "
         f"the parabola is symmetric about {m(f'x = {k}')}."),
        (f"With {m(f'x \\ge {k}')}, find {m('g^{-1}(x)')}.",
         f"Swap: {m(f'x = (y {chr(45) if k > 0 else chr(43)} {abs(k)})^2 {chr(43) if c > 0 else chr(45)} {abs(c)}')}, so "
         f"{m(f'(y {chr(45) if k > 0 else chr(43)} {abs(k)})^2 = {shift(chr(120), -c)}')}. Because {m(f'y \\ge {k}')}, {m(f'y {chr(45) if k > 0 else chr(43)} {abs(k)} \\ge 0')}, so take the nonnegative square root: "
         f"{m(f'g^{{-1}}(x) = {inv_tex}')}."),
        (f"State the domain and range of {m('g^{-1}')}.",
         f"Domain {m(f'[{c}, \\infty)')} (the range of {m('g')}); range {m(f'[{k}, \\infty)')} (the restricted domain of {m('g')})."),
        (f"Check: find {m(f'g^{{-1}}(g({t}))')}.", f"{m(f'g({t}) = {g.subs(x, t)}')} and {m(f'g^{{-1}}({g.subs(x, t)}) = \\sqrt{{{g.subs(x, t) - c}}} {chr(43) if k > 0 else chr(45)} {abs(k)} = {t}')}."),
    ]
    return {"stem": f"Let {m(f'g(x) = {g_tex}')} for {m(f'x \\ge {k}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN6 (textbook Activity 3): inverses from tables
# --------------------------------------------------------------------------
def table_inverse(rng):
    xs = list(range(0, 5))
    while True:
        fv = rng.sample(range(-3, 9), 5)          # distinct: one-to-one
        gv = [rng.choice(range(0, 6)) for _ in xs]
        dup = [v for v in set(gv) if gv.count(v) == 2]
        if len(dup) == 1 and len(set(gv)) == 4 and any(v in xs for v in fv):
            break
    f = dict(zip(xs, fv)); g = dict(zip(xs, gv))
    finv = {v: k for k, v in f.items()}
    a = rng.choice(fv)
    b = rng.choice([v for v in fv if v in xs and v != finv.get(v)] or [fv[0]])
    tf = html_table([m("x"), m("f(x)")], [(m(k), m(v)) for k, v in f.items()], r"Values of \(f(x)\)")
    tg = html_table([m("x"), m("g(x)")], [(m(k), m(v)) for k, v in g.items()], r"Values of \(g(x)\)")
    d = dup[0]; dins = [k for k, v in g.items() if v == d]
    parts = [
        (f"Find {m(f'f^{{-1}}({a})')}.", f"{m(finv[a])}: find {m(a)} in the output column of {m('f')} and read its input."),
        (f"Find {m(f'f(f^{{-1}}({a}))')} and {m(f'f^{{-1}}(f({b}))')} without more lookups. Explain.",
         f"{m(a)} and {m(b)}: an inverse undoes {m('f')}, so each composition returns its starting value."),
        (f"Write the table for {m('f^{-1}')}. What are its domain and range?",
         "Swap the columns: " + ", ".join(m(f"f^{{-1}}({v}) = {k}") for v, k in sorted(finv.items()))
         + f". Domain {m('\\{' + ', '.join(map(str, sorted(fv))) + '\\}')}; range {m('\\{0, 1, 2, 3, 4\\}')}."),
        (f"Does {m('g')} have an inverse? Explain.",
         f"No. {m(f'g({dins[0]}) = g({dins[1]}) = {d}')}, so a reversed table would give the input {m(d)} two outputs."),
    ]
    return {"stem": f"The tables give every value of {m('f')} and {m('g')}.{tf}{tg}", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN6 (textbook Activity 1): an inverse in context, with units
# --------------------------------------------------------------------------
def fare_inverse(rng):
    base = rng.choice([Fr(5, 2), Fr(3), Fr(7, 2), Fr(4)])
    per = rng.choice([Fr(3, 2), Fr(7, 4), Fr(2), Fr(9, 4)])
    miles = rng.choice([6, 8, 10, 12])
    fare = base + per * miles
    parts = [
        (f"Find {m('F(8)')} and explain what it means.",
         f"{m(f'F(8) = {num(base)} + {num(per)}(8) = {num(base + per * 8)}')}: an 8-mile ride costs {m(money(base + per * 8))}."),
        (f"Find {m('F^{-1}(d)')}, the miles you can ride for {m('d')} dollars.",
         f"Solve {m(f'd = {num(base)} + {num(per)}m')} for {m('m')}: {m(f'F^{{-1}}(d) = \\dfrac{{d - {num(base)}}}{{{num(per)}}}')} miles, for {m(f'd \\ge {num(base)}')} (the minimum fare)."),
        (f"Find {m(f'F^{{-1}}({num(fare)})')} and explain what it means.",
         f"{m(f'\\dfrac{{{num(fare)} - {num(base)}}}{{{num(per)}}} = {miles}')}: with {m(money(fare))} you can ride {m(miles)} miles."),
        (f"Find {m('F^{-1}(F(8))')} and explain why the answer makes sense.",
         f"{m(f'F(8) = {num(base + per * 8)}')} and {m(f'F^{{-1}}({num(base + per * 8)}) = 8')}: {m('F')} turns 8 miles into dollars, and {m('F^{-1}')} turns those dollars back into 8 miles."),
    ]
    assert (fare - base) / per == miles
    assert (base + per * 8 - base) / per == 8
    return {"stem": (f"A simplified rideshare fare charges {m(money(base))} plus {m(money(per))} per mile, so a ride of {m('m')} miles costs "
                     f"{m(f'F(m) = {num(base)} + {num(per)}m')} dollars."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: the inverse confused with the reciprocal
# --------------------------------------------------------------------------
def slip_reciprocal(rng):
    while True:
        a, b, c, d = _abcd(rng)
        if c > 0 and b != 0 and d != 0:
            break
    f = (a * x + b) / (c * x + d)
    steps, inv_tex, inv = rational_inverse_steps(a, b, c, d, "f")
    f0 = sp.Rational(b, d)
    wrong = (c * x + d) / (a * x + b)
    w = wrong.subs(x, f0)
    assert w != 0
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec; color: #1a1a1a;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(rf'f^{{-1}}(x) = \dfrac{{1}}{{f(x)}} = \dfrac{{{lin(c, d)}}}{{{lin(a, b)}}}')}</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"{m('f^{-1}')} means the inverse function, not the reciprocal {m('1/f(x)')}; the {m('-1')} is not an exponent."),
        (f"Show the student's answer fails: {m(f'f(0) = {sp.latex(f0)}')}. Does the student's function send {m(sp.latex(f0))} back to {m(0)}?",
         f"No: it gives {m(sp.latex(w))}. An inverse must return {m(0)}."),
        (f"Find {m('f^{-1}(x)')} correctly.", steps + f" Here {m(rf'x \ne {fq(a, c)}')}, since {m('f')} never outputs {m(fq(a, c))}."),
    ]
    return {"stem": f"Let {m(rf'f(x) = \dfrac{{{lin(a, b)}}}{{{lin(c, d)}}}')}. A student was asked to find {m('f^{-1}(x)')}.{work}",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: slopes of inverse functions are reciprocals at mirrored points
# --------------------------------------------------------------------------
def inverse_slope_bridge(rng):
    mm = rng.choice([2, 3, 4]); bb = rng.choice([-5, -1, 3, 5])
    a = rng.choice([1, 2])
    fa = a ** 3; slope = 3 * a * a
    parts = [
        (f"Let {m(f'f(x) = {lin(mm, bb)}')}. Find {m('f^{-1}(x)')}. Compare the slopes of {m('f')} and {m('f^{-1}')}.",
         f"{m(f'f^{{-1}}(x) = \\dfrac{{{shift(chr(120), -bb)}}}{{{mm}}}')}. Slopes {m(mm)} and {m(f'\\dfrac{{1}}{{{mm}}}')}: reciprocals. "
         f"Swapping {m('x')} and {m('y')} swaps rise and run."),
        (f"Let {m('g(x) = x^3')}. The point {m(f'({a}, {fa})')} is on the graph of {m('g')}. What point is on the graph of {m('g^{-1}')}?",
         f"{m(f'({fa}, {a})')}: since {m(f'g({a}) = {fa}')}, {m(f'g^{{-1}}({fa}) = {a}')}. The graphs are mirror images across {m('y = x')}."),
        (f"The tangent line to {m('g')} at {m(f'({a}, {fa})')} has slope {m(slope)}. What slope would you predict for the tangent line to {m('g^{-1}')} at your point from part (b)? Why?",
         f"{m(f'\\dfrac{{1}}{{{slope}}}')}. Reflecting across {m('y = x')} swaps rise and run, so when the original tangent has a finite, nonzero slope, the tangent at the mirrored point has the reciprocal slope. "
         f"In calculus this is the derivative of an inverse: {m(f'(g^{{-1}})^\\prime({fa}) = \\dfrac{{1}}{{g^\\prime({a})}}')}."),
    ]
    assert sp.diff(x ** 3, x).subs(x, a) == slope
    assert sp.simplify(sp.diff(x ** sp.Rational(1, 3), x).subs(x, fa)) == sp.Rational(1, slope)
    return {"stem": "Inverse functions undo each other. Here is what that does to slopes.", "parts": parts, "figure": None,
            "bridge_note": "Derivative of an inverse: slopes at mirrored points are reciprocals."}


TEMPLATES = {
    "checkit_rational": checkit_rational,
    "checkit_rational_neg": checkit_rational_neg,
    "checkit_power": checkit_power,
    "checkit_root": checkit_root,
    "rational_verify": rational_verify,
    "candidates": candidates,
    "horizontal_line_test": horizontal_line_test,
    "restricted_square": restricted_square,
    "table_inverse": table_inverse,
    "fare_inverse": fare_inverse,
    "slip_reciprocal": slip_reciprocal,
    "inverse_slope_bridge": inverse_slope_bridge,
}
