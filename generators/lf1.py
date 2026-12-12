"""LF1 Slope and Average Rate of Change: templates. Item-type IDs refer to blueprints/ch1.md.

Answer forms (CONVENTIONS.md): exact. Reduced fractions (\\dfrac), simplified radicals,
no decimals unless the problem gives decimals. Context answers carry units.
Every template computes its answer with SymPy/Fraction and asserts it.
"""
from fractions import Fraction
from math import gcd

import sympy as sp

from common import x, m, num, plot_polyline, plot_lines, lattice_points

t = sp.symbols("t")


# --------------------------------------------------------------------------
# formatting helpers
# --------------------------------------------------------------------------
def fr(q):
    """Exact rational as an integer or a (display) fraction, sign in front."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def pt(p):
    return f"({fr(p[0])}, {fr(p[1])})"


def paren(v):
    """Wrap a negative number in parentheses for substitution."""
    s = fr(v) if not isinstance(v, str) else v
    return f"({s})" if s.startswith("-") else s


def _radical_terms(expr):
    """expr = sum of k*sqrt(r) and a rational -> [(Fraction k, int r)], r = 1 for the rational part."""
    out = []
    for term in sp.Add.make_args(sp.expand(expr)):
        coef, rest = term.as_coeff_Mul()
        if rest == 1:
            out.append((Fraction(int(coef.p), int(coef.q)), 1))
        else:
            assert isinstance(rest, sp.Pow) and rest.exp == sp.Rational(1, 2), term
            out.append((Fraction(int(coef.p), int(coef.q)), int(rest.base)))
    return out


def exact_quotient(numer, den):
    """LaTeX for numer/den where numer may contain square roots: one reduced fraction,
    positive term first, e.g. \\dfrac{\\sqrt{11}-\\sqrt{5}}{2}."""
    numer = sp.simplify(numer)
    if numer.is_Rational:
        return fr(Fraction(int(numer.p), int(numer.q)) / den)
    terms = _radical_terms(numer)
    assert all(k.denominator == 1 for k, _ in terms)
    g = abs(den)
    for k, _ in terms:
        g = gcd(g, abs(k.numerator))
    terms = [(k / g, r) for k, r in terms]
    d = den // g
    if d < 0:
        terms = [(-k, r) for k, r in terms]
        d = -d
    terms.sort(key=lambda kr: (kr[0] < 0, kr[1] == 1))

    def term_tex(k, r, first):
        k = int(k)
        sign = "-" if k < 0 else ("" if first else "+")
        a = abs(k)
        if r == 1:
            body = str(a)
        else:
            body = (f"{a}" if a != 1 else "") + f"\\sqrt{{{r}}}"
        return sign + body

    shown = sum(sp.Integer(int(k)) * sp.sqrt(r) for k, r in terms) / d
    assert sp.simplify(shown - numer / den) == 0, "displayed form must equal the value"
    top = "".join(term_tex(k, r, i == 0) for i, (k, r) in enumerate(terms))
    return top if d == 1 else f"\\dfrac{{{top}}}{{{d}}}"


def arc_answer(F, fexpr, a, b, var="x"):
    """(answer_html, value) for the average rate of change of fexpr on [a, b]."""
    fa = sp.simplify(fexpr.subs(x, a))
    fb = sp.simplify(fexpr.subs(x, b))
    val = sp.simplify((fb - fa) / (b - a))
    tex = exact_quotient(fb - fa, b - a)
    assert abs(float(val) - float((fexpr.subs(x, b) - fexpr.subs(x, a)) / (b - a))) < 1e-12
    def val_tex(v):
        return fr(Fraction(int(v.p), int(v.q))) if v.is_Rational else sp.latex(v)
    html = (f"{m(f'{F}({a}) = ' + val_tex(fa))} and {m(f'{F}({b}) = ' + val_tex(fb))}, so the average rate of change is "
            + m(r"\dfrac{" + f"{F}({b}) - {F}({a})" + "}{" + f"{b} - {paren(a)}" + "} = " + tex) + ".")
    return html, val, tex


def _name(rng, avoid=()):
    n = rng.choice([n for n in ["f", "g", "k", "p", "q"] if n not in avoid])
    return n


# --------------------------------------------------------------------------
# LF1.a (CheckIt task 1): average rate of change of a polynomial / root / rational
# --------------------------------------------------------------------------
def arc_polynomial(rng):
    for _ in range(500):
        d1 = rng.choice([2, 3, 4]); d2 = rng.choice([0, 1, 2]); d3 = rng.choice([0, 1])
        f = (rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]) * x ** d1 + rng.choice(range(-4, 5)) * x ** d2
             + rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]) * x ** d3)
        if sp.degree(f, x) < 2:
            continue
        a = rng.choice(range(-4, 5)); b = a + rng.choice(range(2, 7))
        if max(abs(f.subs(x, a)), abs(f.subs(x, b))) > 400:
            continue  # keep hand arithmetic reasonable for written work
        break
    else:
        raise RuntimeError("no valid draw for this seed")
    html, val, tex = arc_answer("f", f, a, b)
    assert val == sp.Rational(f.subs(x, b) - f.subs(x, a), b - a)
    return {"stem": "", "parts": [(f"Find the average rate of change of {m('f(x) = ' + sp.latex(f, order='lex'))} on the interval {m(f'[{a},{b}]')}.", html)],
            "figure": None}


def arc_root(rng):
    for _ in range(500):
        c = rng.choice(range(1, 5)); d = rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        f = sp.sqrt(c * x + d)
        a = round(-d / c) + rng.choice(range(2, 7)); b = a + rng.choice(range(2, 7))
        if c * a + d > 0:
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    html, val, tex = arc_answer("f", f, a, b)
    assert abs(float(val) - (float(sp.sqrt(c * b + d)) - float(sp.sqrt(c * a + d))) / (b - a)) < 1e-12
    note = ""
    if not val.is_Rational:
        note = " (An equivalent split form, such as CheckIt may print, is also correct.)"
    return {"stem": "", "parts": [(f"Find the average rate of change of {m('f(x) = ' + sp.latex(f))} on the interval {m(f'[{a},{b}]')}.", html + note)],
            "figure": None}


def arc_rational(rng):
    for _ in range(500):
        c = rng.choice(range(1, 5)); d = rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
        e = rng.choice(range(-4, 5)); f0 = rng.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        f = (e * x + f0) / (c * x + d)
        if sp.simplify(f).is_number:
            continue  # numerator a multiple of the denominator: constant function
        a = round(-d / c) + rng.choice(range(2, 7)); b = a + rng.choice(range(2, 7))
        if c * a + d > 0:  # the whole interval is to the right of the vertical asymptote
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    html, val, tex = arc_answer("f", f, a, b)
    assert val == (sp.Rational(e * b + f0, c * b + d) - sp.Rational(e * a + f0, c * a + d)) / (b - a)
    return {"stem": "", "parts": [(f"Find the average rate of change of {m('f(x) = ' + sp.latex(f).replace(chr(92) + 'frac', chr(92) + 'dfrac'))} on the interval {m(f'[{a},{b}]')}.", html)],
            "figure": None}


# --------------------------------------------------------------------------
# LF1.b, LF1.c, LF1.d (CheckIt task 2): slope of a line from a graph, a table, two points
# --------------------------------------------------------------------------
def slope_three_ways(rng, fname_tag):
    W = 7
    # graph: slope in {-3, -2.5, ..., 3} \ {0}, intercept +-1..6, at least 2 grid points in view
    for _ in range(500):
        mg = Fraction(rng.choice([k for k in range(-6, 7) if k != 0]), 2)
        bg = rng.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        lp = lattice_points(mg, bg, -W, W)
        if len(lp) >= 3:
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    # table and two points: one whole-number slope, one k + j/d (CheckIt)
    d = rng.choice([2, 3, 4, 5])
    slopes = [Fraction(rng.choice([k for k in range(-5, 6) if k != 0])),
              Fraction(rng.choice(range(-5, 6))) + Fraction(rng.choice(range(1, d)), d)]
    rng.shuffle(slopes)
    mt = slopes.pop()
    bt = rng.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
    if mt.denominator == 1:
        xs = sorted(rng.sample(range(-7, 8), rng.choice([4, 5])))
    else:
        xs = sorted(rng.sample(range(-3 * mt.denominator, 3 * mt.denominator + 1, mt.denominator), rng.choice([4, 5])))
    rows = [(xv, mt * xv + bt) for xv in xs]
    assert all(r[1].denominator == 1 for r in rows)
    mp = slopes.pop()
    p1 = (rng.choice(range(-8, 9)), rng.choice(range(-8, 9)))
    run = rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]) if mp.denominator == 1 else rng.choice([-3, -2, -1, 1, 2, 3]) * mp.denominator
    p2 = (p1[0] + run, p1[1] + mp * run)
    assert Fraction(p2[1] - p1[1], 1) / (p2[0] - p1[0]) == mp

    # graph figure (no marked points, CheckIt style)
    fig = plot_lines([{"name": "", "m": mg, "b": bg}], f"{fname_tag}", "Line for part (a)", window=W)
    fig["label"] = "Graph for part (a)"
    fig["alt"] = (f"Graph for part (a): one straight line drawn across the whole grid, from edge to edge. "
                  f"No points are marked. Grid lines are 1 unit apart, and both axes run from {-W} to {W}. "
                  f"The grid points the line passes through are listed in the table below the graph.")
    fig["table"] = [(fr(px), fr(py)) for px, py in lp]
    fig["table_headers"] = [r"\(x\)", r"\(y\)"]
    fig["table_caption"] = "Grid points on the line in part (a)"
    fig["table_toggle"] = "Grid points on the line in part (a)"
    (gx1, gy1), (gx2, gy2) = lp[0], lp[-1]
    assert Fraction(gy2 - gy1, gx2 - gx1) == mg

    from common import html_table
    tbl = html_table([r"\(x\)", r"\(y\)"], [(fr(a), fr(b)) for a, b in rows], "Table of points on the line in part (b)")
    (tx1, ty1), (tx2, ty2) = rows[0], rows[-1]
    parts = [
        ("The line graphed above.",
         f"{m(f'm = {fr(mg)}')}. For example, from {m(pt(lp[0]))} to {m(pt(lp[-1]))}: "
         f"{m(r'\dfrac{' + f'{gy2} - {paren(gy1)}' + '}{' + f'{gx2} - {paren(gx1)}' + '} = ' + fr(mg))}."),
        (f"The line defined by the table below.{tbl}",
         f"{m(f'm = {fr(mt)}')}. For example, using the first and last rows: "
         f"{m(r'\dfrac{' + f'{fr(ty2)} - {paren(ty1)}' + '}{' + f'{tx2} - {paren(tx1)}' + '} = ' + fr(mt))}."),
        (f"The line through the points {m(pt(p1))} and {m(pt(p2))}.",
         f"{m(f'm = {fr(mp)}')}, since {m(r'\dfrac{' + f'{fr(p2[1])} - {paren(p1[1])}' + '}{' + f'{fr(p2[0])} - {paren(p1[0])}' + '} = ' + fr(mp))}."),
    ]
    return {"stem": "Calculate the slope of each line.", "parts": parts, "figures": [fig]}


# --------------------------------------------------------------------------
# LF1.a (Quiz 2, Midterm 7A): quadratic on two intervals; is it linear?
# --------------------------------------------------------------------------
def quadratic_two_intervals(rng):
    F = _name(rng)
    for _ in range(500):
        A = rng.choice([-3, -2, -1, 1, 2, 3]); B = rng.choice(range(-5, 6)); C = rng.choice(range(-6, 7))
        f = A * x ** 2 + B * x + C
        a1 = rng.choice([-4, -3, -2]); b1 = a1 + rng.choice([3, 4, 5])
        a2 = rng.choice(range(0, 3)); b2 = a2 + rng.choice([2, 3, 4])
        r1 = sp.Rational(f.subs(x, b1) - f.subs(x, a1), b1 - a1)
        r2 = sp.Rational(f.subs(x, b2) - f.subs(x, a2), b2 - a2)
        if r1 != r2 and r1 != 0 and r2 != 0 and (a1, b1) != (a2, b2):
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    h1, v1, _ = arc_answer(F, f, a1, b1)
    h2, v2, _ = arc_answer(F, f, a2, b2)
    assert (v1, v2) == (r1, r2)
    parts = [
        (f"Find the average rate of change of {m(F)} on {m(f'[{a1},{b1}]')}.", h1),
        (f"Find the average rate of change of {m(F)} on {m(f'[{a2},{b2}]')}.", h2),
        (f"Could the graph of {m(F)} be a line? Use your answers to parts (a) and (b) to explain.",
         f"No. The average rates of change on the two intervals are different ({m(fr(Fraction(int(r1.p), int(r1.q))))} and "
         f"{m(fr(Fraction(int(r2.p), int(r2.q))))}). A line has the same rate of change, its slope, on every interval."),
    ]
    return {"stem": f"Let {m(f'{F}(x) = ' + sp.latex(f, order='lex'))}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF1.e (textbook extension): average rate of change read from a graph; a 0 rate
# on an interval where the graph is not flat
# --------------------------------------------------------------------------
def _polyline(rng):
    for _ in range(2000):
        xs = list(range(-5, 6))
        ys = [rng.choice(range(-3, 4))]
        s = rng.choice([-2, -1, 1, 2])
        pts = [(xs[0], ys[0])]
        for i in range(1, len(xs)):
            if rng.random() < 0.45:
                s = rng.choice([v for v in [-2, -1, 1, 2] if v != s])
            ys.append(ys[-1] + s)
        if max(abs(v) for v in ys) <= 6:
            # keep only the turning vertices (plus ends)
            pts = [(xs[0], ys[0])]
            for i in range(1, len(xs) - 1):
                if (ys[i] - ys[i - 1]) != (ys[i + 1] - ys[i]):
                    pts.append((xs[i], ys[i]))
            pts.append((xs[-1], ys[-1]))
            if 3 <= len(pts) - 2 <= 5:
                return pts, dict(zip(xs, ys))
    else:
        raise RuntimeError("no valid draw for this seed")
    raise RuntimeError("no polyline")


def _moves(val, p, q):
    """'falls from 4 to 0 and then rises back to 4', from the integer values on [p, q]."""
    runs = []
    for k in range(p, q):
        d = "rises" if val[k + 1] > val[k] else "falls"
        if runs and runs[-1][0] == d:
            runs[-1][2] = val[k + 1]
        else:
            runs.append([d, val[k], val[k + 1]])
    assert all(val[k + 1] != val[k] for k in range(p, q))
    out = []
    for i, (d, y0, y1) in enumerate(runs):
        last = i == len(runs) - 1
        txt = f"{d} from {m(y0)} to {m(y1)}" if i == 0 else f"{d} {'back ' if last and y1 == val[p] else ''}to {m(y1)}"
        out.append(txt)
    if len(out) == 1:
        return out[0]
    return ", ".join(out[:-1]) + ", and then " + out[-1]


def graph_arc(rng, fname_tag):
    F = _name(rng)
    for _ in range(2000):
        pts, val = _polyline(rng)
        zero = [(p, q) for p in val for q in val if q - p >= 4 and val[p] == val[q]
                and len({val[k] for k in range(p, q + 1)}) > 2]
        nonz = [(p, q) for p in val for q in val if 3 <= q - p <= 6 and val[q] != val[p]
                and Fraction(val[q] - val[p], q - p).denominator != 1]
        if zero and nonz:
            I2 = rng.choice(zero); I1 = rng.choice(nonz)
            if I1 != I2:
                break
    else:
        raise RuntimeError("no valid draw for this seed")
    (p1, q1), (p2, q2) = I1, I2
    r1 = Fraction(val[q1] - val[p1], q1 - p1)
    assert val[q2] == val[p2]
    fig = plot_polyline(pts, F, f"{fname_tag}")
    fig["table_headers"] = [r"\(x\)", f"\\({F}(x)\\)"]
    fig["table_caption"] = f"Selected values of \\({F}(x)\\) on the graph, every 0.5 unit"
    fig["table_toggle"] = "Table of values for the graph"
    parts = [
        (f"Find the average rate of change of {m(F)} on {m(f'[{p1},{q1}]')}.",
         f"{m(f'{F}({p1}) = {val[p1]}')} and {m(f'{F}({q1}) = {val[q1]}')}, so the average rate of change is "
         f"{m(r'\dfrac{' + f'{val[q1]} - {paren(val[p1])}' + '}{' + f'{q1} - {paren(p1)}' + '} = ' + fr(r1))}."),
        (f"Find the average rate of change of {m(F)} on {m(f'[{p2},{q2}]')}.",
         f"{m(f'{F}({p2}) = {val[p2]}')} and {m(f'{F}({q2}) = {val[q2]}')}, so the average rate of change is "
         f"{m(r'\dfrac{' + f'{val[q2]} - {paren(val[p2])}' + '}{' + f'{q2} - {paren(p2)}' + '} = 0')}."),
        (f"Describe what the graph of {m(F)} does between {m(f'x = {p2}')} and {m(f'x = {q2}')}. How does that fit with your answer to part (b)?",
         f"The graph {_moves(val, p2, q2)}. The endpoints have the same output, {m(val[p2])}, and an average rate of change uses only the endpoint outputs, "
         f"so the net change is {m(0)} and the average rate of change is {m(0)}."),
    ]
    return {"stem": f"Use the graph of {m(F)} below.", "parts": parts, "figure": fig}


# --------------------------------------------------------------------------
# LF1.c (Midterm 7B): slopes of two lines from a graph; steepness vs sign
# --------------------------------------------------------------------------
def two_lines_steepness(rng, fname_tag):
    W = 6
    Fa, Fb = "f", "g"
    for _ in range(2000):
        mf = Fraction(rng.choice([1, 2, 3, 4, 5]), rng.choice([2, 3, 4]))
        if mf.denominator == 1 or mf.numerator == 1 and mf.denominator == 1:
            continue
        mg = -Fraction(rng.choice([2, 3, 5, 3]), rng.choice([1, 1, 2]))
        if not (abs(mg) > abs(mf) and abs(mg) - abs(mf) >= Fraction(1, 2)):
            continue
        bf = rng.choice(range(-4, 3)); bg = rng.choice(range(-2, 5))
        lf = lattice_points(mf, bf, -W + 1, W - 1); lg = lattice_points(mg, bg, -W + 1, W - 1)
        if len(lf) >= 2 and len(lg) >= 2 and bf != bg:
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    mk_f = [lf[0], lf[-1]] if lf[-1][0] - lf[0][0] <= 2 * mf.denominator else [lf[len(lf) // 2 - 1], lf[len(lf) // 2]]
    mk_g = [lg[0], lg[1]] if len(lg) >= 2 else lg
    for mk, mm in ((mk_f, mf), (mk_g, mg)):
        (a1, b1), (a2, b2) = mk
        assert Fraction(b2 - b1, a2 - a1) == mm
    fig = plot_lines([{"name": Fa, "m": mf, "b": bf, "marks": mk_f, "label_at": mk_f[-1][0] + 1.2, "label_dy": -0.75},
                      {"name": Fb, "m": mg, "b": bg, "marks": mk_g, "label_at": mk_g[0][0]}],
                     f"{fname_tag}", f"Lines {Fa} and {Fb}", window=W)
    fig["alt"] = (f"Two straight lines drawn across the grid, from edge to edge. "
                  f"Line {Fa} is blue and solid, with filled dots at {pt(mk_f[0])} and {pt(mk_f[1])}. "
                  f"Line {Fb} is red and dashed, with filled dots at {pt(mk_g[0])} and {pt(mk_g[1])}. "
                  f"Each line is labeled with its name. Grid lines are 1 unit apart, and both axes run from {-W} to {W}.")
    fig["table"] = [(m(Fa), fr(px), fr(py)) for px, py in mk_f] + [(m(Fb), fr(px), fr(py)) for px, py in mk_g]
    fig["table_headers"] = ["Line", r"\(x\)", r"\(y\)"]
    fig["table_caption"] = "Marked points on lines f and g"
    fig["table_toggle"] = "Marked points on the lines"

    def sl(mk, mm):
        (a1, b1), (a2, b2) = mk
        return m(r"\dfrac{" + f"{b2} - {paren(b1)}" + "}{" + f"{a2} - {paren(a1)}" + "} = " + fr(mm))

    parts = [
        (f"Find the slope of line {m(Fa)}.", f"{sl(mk_f, mf)}."),
        (f"Find the slope of line {m(Fb)}.", f"{sl(mk_g, mg)}."),
        (f"Which line is steeper? Explain using your slopes.",
         f"Line {m(Fb)}. Steepness is the size of the slope, ignoring its sign: {m(f'\\left|{fr(mg)}\\right| = {fr(abs(mg))}')} is greater than "
         f"{m(f'\\left|{fr(mf)}\\right| = {fr(mf)}')}. A negative slope is not \"less steep\"; its sign only shows direction."),
        (f"Which line rises as you read from left to right, and which falls? How do the slopes show this?",
         f"Line {m(Fa)} rises, since its slope is positive. Line {m(Fb)} falls, since its slope is negative."),
    ]
    return {"stem": f"Use the graph of the lines {m(Fa)} and {m(Fb)} below.", "parts": parts, "figure": fig}


# --------------------------------------------------------------------------
# LF1.b (Quiz 2): tables; which could be linear?
# --------------------------------------------------------------------------
def which_table_linear(rng):
    from common import html_table
    for _ in range(2000):
        d = rng.choice([2, 3])
        ml = Fraction(rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]) * d + rng.choice([1, d - 1]), d) * rng.choice([1, -1])
        if ml.denominator == 1:
            continue
        xs = sorted(rng.sample(range(-3 * d, 3 * d + 1, d), 4))
        if len({xs[i + 1] - xs[i] for i in range(3)}) == 1:
            continue  # uneven spacing, as in CheckIt
        bl = rng.choice(range(-6, 7))
        A = rng.choice([-1, 1]); B = rng.choice(range(-3, 4)); C = rng.choice(range(-5, 6))
        lin = [ml * v + bl for v in xs]
        quad = [A * v * v + B * v + C for v in xs]
        if all(abs(v) <= 40 for v in lin + quad) and all(Fraction(v).denominator == 1 for v in lin):
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    P, Q = ("p", "q") if rng.random() < 0.5 else ("q", "p")
    tabs = {P: lin, Q: quad}
    order = sorted(tabs)  # show p then q
    stem_tables = "".join(html_table([r"\(x\)", m(f"{nm}(x)")], [(fr(a), fr(b)) for a, b in zip(xs, tabs[nm])], f"Values of {m(f'{nm}(x)')}")
                          for nm in order)

    def r(vals, i, j):
        return Fraction(vals[j] - vals[i], xs[j] - xs[i])

    ans_a = []
    for nm in order:
        v = tabs[nm]
        ans_a.append(f"{m(nm)}: {m(fr(r(v, 0, 1)))} on {m(f'[{xs[0]},{xs[1]}]')} and {m(fr(r(v, 1, 3)))} on {m(f'[{xs[1]},{xs[3]}]')}")
    assert r(lin, 0, 1) == r(lin, 1, 3) == ml and r(quad, 0, 1) != r(quad, 1, 3)
    assert all(r(lin, i, i + 1) == ml for i in range(3))
    parts = [
        (f"For each function, find the average rate of change from {m(f'x = {xs[0]}')} to {m(f'x = {xs[1]}')}, and from {m(f'x = {xs[1]}')} to {m(f'x = {xs[3]}')}.",
         "; ".join(ans_a) + "."),
        ("Which function could be linear? Explain.",
         f"{m(P)}. Check every pair of consecutive rows: "
         + ", ".join(f"from {m(f'x = {xs[i]}')} to {m(f'x = {xs[i + 1]}')} the rate is {m(fr(r(lin, i, i + 1)))}" for i in range(3))
         + f". All four points fit one line of slope {m(fr(ml))}, and a linear function has the same rate on every interval. "
         f"(A table can fit a line without proving the function is linear between its rows, which is why we say <em>could be</em>.) "
         f"The rates for {m(Q)} differ, so {m(Q)} is not linear."),
        (f"For the function you chose in part (b), find the slope between its first and last rows. Does it match your rates from part (a)?",
         f"{m(r'\dfrac{' + f'{fr(lin[3])} - {paren(lin[0])}' + '}{' + f'{xs[3]} - {paren(xs[0])}' + '} = ' + fr(ml))}. Yes, it matches the rate on both intervals in part (a)."),
    ]
    return {"stem": f"The tables give some values of two functions, {m('p')} and {m('q')}.{stem_tables}", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF1.f (textbook extension, Check Your Understanding 3): context, units, meaning
# --------------------------------------------------------------------------
def _rate(q):
    """Context rate: exact decimal, plus the fraction form when they differ."""
    q = Fraction(q)
    return m(num(q)) + ("" if q.denominator == 1 else f" (or {m(fr(q))})")


def barrel_context(rng):
    from common import html_table
    for _ in range(2000):
        times = [0, 2, 4, 7, 10]
        rates = sorted(rng.sample([-6, -5, -4, -3, -2, -1], 4))  # draining fastest at the start
        V = [rng.choice(range(55, 70))]
        for i in range(4):
            V.append(V[-1] + rates[i] * (times[i + 1] - times[i]))
        if V[-1] <= 5:
            continue
        rA = Fraction(V[2] - V[0], times[2] - times[0])
        rB = Fraction(V[4] - V[2], times[4] - times[2])
        if rA != rB and rA.denominator in (1, 2) and rB.denominator in (1, 2):
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    tbl = html_table([r"Time \(t\) (minutes)", r"Water \(V(t)\) (gallons)"], [(a, b) for a, b in zip(times, V)],
                     "Water in the rain barrel")
    faster = "the first" if abs(rA) > abs(rB) else "the second"
    parts = [
        (f"Find the average rate of change of {m('V')} on {m(f'[0,{times[2]}]')}. Include units.",
         f"{m(r'\dfrac{V(' + str(times[2]) + ') - V(0)}{' + str(times[2]) + r' - 0} = \dfrac{' + f'{V[2]} - {V[0]}' + '}{' + str(times[2]) + '}')} = {_rate(rA)} gallons per minute."),
        (f"Find the average rate of change of {m('V')} on {m(f'[{times[2]},{times[4]}]')}. Include units.",
         f"{m(r'\dfrac{' + f'{V[4]} - {V[2]}' + '}{' + f'{times[4]} - {times[2]}' + '}')} = {_rate(rB)} gallons per minute."),
        ("Explain what your answer to part (a) means for the water in the barrel.",
         f"During the first {times[2]} minutes, the amount of water decreased by {num(-rA)} gallons per minute on average. "
         f"It need not have dropped by exactly {num(-rA)} gallons in each minute."),
        ("On which of the two intervals did the barrel drain faster on average? Explain.",
         f"On {faster} interval: its rate has the larger size ({num(abs(rA if faster == 'the first' else rB))} gallons per minute versus "
         f"{num(abs(rB if faster == 'the first' else rA))}). Both rates are negative because the water is decreasing."),
    ]
    return {"stem": f"Water drains from a rain barrel. The table gives the amount of water {m('V(t)')}, in gallons, {m('t')} minutes after the drain is opened.{tbl}",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF1.g (textbook Activity 10): zero vs undefined slope
# --------------------------------------------------------------------------
def zero_vs_undefined(rng):
    yv = rng.choice(range(-6, 7)); xa, xb = sorted(rng.sample(range(-7, 8), 2))
    xv = rng.choice(range(-6, 7)); ya, yb = rng.sample(range(-7, 8), 2)
    if rng.random() < 0.5:
        xa, xb = xb, xa
    parts = [
        (f"The line through {m(f'({xa}, {yv})')} and {m(f'({xb}, {yv})')}.",
         f"{m(r'\dfrac{' + f'{yv} - {paren(yv)}' + '}{' + f'{xb} - {paren(xa)}' + r'} = \dfrac{0}{' + str(xb - xa) + '} = 0')}."),
        (f"The line through {m(f'({xv}, {ya})')} and {m(f'({xv}, {yb})')}.",
         f"Undefined. The rise is {m(f'{yb} - {paren(ya)} = {yb - ya}')}, but the run is {m(f'{xv} - {paren(xv)} = 0')}, and division by zero is undefined."),
        ("Classify each line as horizontal or vertical. Explain how the coordinates of the two points account for the slope you found.",
         "The line in part (a) is horizontal: its two points have the same \\(y\\)-coordinate, so the rise is 0 over a nonzero run, and the slope is 0. "
         "The line in part (b) is vertical: its two points have the same \\(x\\)-coordinate, so the run is 0, and division by zero is undefined."),
    ]
    assert xa != xb and ya != yb
    return {"stem": "Find the slope of each line.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: squaring a negative endpoint without parentheses
# --------------------------------------------------------------------------
def slip_negative_square(rng):
    F = _name(rng)
    for _ in range(500):
        B = rng.choice([-5, -4, -3, -2, 2, 3, 4, 5]); C = rng.choice(range(-5, 6))
        a = rng.choice([-4, -3, -2]); b = rng.choice([1, 2, 3])
        f = x ** 2 + B * x + C
        fa_right = int(f.subs(x, a)); fb = int(f.subs(x, b))
        fa_wrong = -a * a + B * a + C  # treats -a^2 as -(a^2)
        wrong = Fraction(fb - fa_wrong, b - a); right = Fraction(fb - fa_right, b - a)
        if wrong != right and b != -a and right.denominator == 1:
            break
    else:
        raise RuntimeError("no valid draw for this seed")
    fl = sp.latex(f, order='lex')
    Bt = f"+ {B}" if B > 0 else f"- {-B}"
    Ct = "" if C == 0 else (f"+ {C}" if C > 0 else f"- {-C}")
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(f'{F}({a}) = {a}^2 {Bt}({a}) {Ct} = {fa_wrong}')}<br/>"
            f"{m(f'{F}({b}) = {b}^2 {Bt}({b}) {Ct} = {fb}')}<br/>"
            f"{m(r'\dfrac{' + f'{F}({b}) - {F}({a})' + '}{' + f'{b} - ({a})' + r'} = \dfrac{' + f'{fb} - {paren(fa_wrong)}' + '}{' + str(b - a) + '} = ' + fr(wrong))}</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"In the first line, the student wrote {m(f'{a}^2')} instead of {m(f'({a})^2')}. By the order of operations, "
         f"{m(f'{a}^2 = -({-a}^2) = {-a*a}')}, but the whole input {m(a)} must be squared: {m(f'({a})^2 = {a*a}')}. "
         f"So {m(f'{F}({a}) = {fa_right}')}, not {m(fa_wrong)}."),
        ("Give the correct average rate of change.",
         m(r"\dfrac{" + f"{fb} - {paren(fa_right)}" + "}{" + str(b - a) + "} = " + fr(right)) + "."),
    ]
    return {"stem": f"A student was asked: <em>Find the average rate of change of {m(f'{F}(x) = {fl}')} on {m(f'[{a},{b}]')}.</em>{work}",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge (proposed): average velocity on shrinking intervals -> instantaneous velocity
# --------------------------------------------------------------------------
def velocity_bridge(rng):
    v0 = rng.choice([48, 64, 80, 96]); s0 = rng.choice([0, 4, 6])
    s = -16 * t ** 2 + v0 * t + s0
    hs = [sp.Rational(1, 2), sp.Rational(1, 10), sp.Rational(1, 100)]

    def avg(hv):
        return sp.Rational(s.subs(t, 1 + hv) - s.subs(t, 1), 1) / hv

    assert all(avg(hv) == v0 - 32 - 16 * hv for hv in [sp.Integer(1)] + hs)
    rows = ", ".join(f"{m(f'[1, {num(1 + hv)}]')}: {m(num(avg(hv)))}" for hv in hs)
    parts = [
        (f"Find the average rate of change of {m('s')} on {m('[1,2]')}. Include units. (This is the ball's <em>average velocity</em>.)",
         f"{m(f's(1) = {s.subs(t, 1)}')} and {m(f's(2) = {s.subs(t, 2)}')}, so {m(r'\dfrac{' + f'{s.subs(t, 2)} - {s.subs(t, 1)}' + '}{2 - 1} = ' + str(avg(sp.Integer(1))))} feet per second."),
        (f"Find the average velocity on {m('[1, 1.5]')}, {m('[1, 1.1]')}, and {m('[1, 1.01]')}.",
         f"{rows} (feet per second)."),
        (f"As the interval shrinks toward {m('t = 1')}, what number do the average velocities approach? What do you think that number describes?",
         f"They approach {m(v0 - 32)} feet per second. It describes how fast the ball's height is changing at the single instant {m('t = 1')}: "
         f"its <em>instantaneous</em> velocity. In calculus, this instantaneous rate is called the <em>derivative</em> of {m('s')} at {m('t = 1')}."),
    ]
    return {"stem": f"A ball is thrown upward. Its height after {m('t')} seconds is {m('s(t) = ' + sp.latex(s))} feet.",
            "parts": parts, "figure": None,
            "bridge_note": "Average rate of change on shrinking intervals approaches the instantaneous rate (the derivative); secant slopes approach the tangent slope"}


TEMPLATES = {
    "arc_polynomial": arc_polynomial,
    "arc_root": arc_root,
    "arc_rational": arc_rational,
    "slope_three_ways": slope_three_ways,
    "quadratic_two_intervals": quadratic_two_intervals,
    "graph_arc": graph_arc,
    "two_lines_steepness": two_lines_steepness,
    "which_table_linear": which_table_linear,
    "barrel_context": barrel_context,
    "zero_vs_undefined": zero_vs_undefined,
    "slip_negative_square": slip_negative_square,
    "velocity_bridge": velocity_bridge,
}
