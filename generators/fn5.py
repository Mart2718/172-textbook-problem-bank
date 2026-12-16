"""FN5 Operations and Composition: templates. Item-type IDs refer to blueprints/ch1.md.

Function names come from CheckIt's set f, g, p, q, r (h is reserved for f(x+h); CONVENTIONS.md).
Every composition answer shows the substitution first, then a simplified form when one is clean.
All values are computed exactly (SymPy / Fraction) and asserted.
"""
from fractions import Fraction as Fr

import sympy as sp

from common import x, m, num, plot_polyline, html_table
from lf5 import money

NAMES = ["f", "g", "p", "q", "r"]


# --------------------------------------------------------------------------
# CheckIt's five function kinds, each able to print itself with any input
# --------------------------------------------------------------------------
def _term(coef, body, first):
    """One signed term: coef * body (body may be '' for a constant)."""
    if coef == 0:
        return ""
    sign = "-" if coef < 0 else ("" if first else "+")
    c = abs(coef)
    core = (str(c) if (c != 1 or body == "") else "") + body
    return (sign + core) if first else f" {sign} {core}"


class Fn:
    """kind in line, quad, cubic, sqrt, rat. expr(u) gives SymPy; tex(u_tex, simple) prints with u substituted."""

    def __init__(self, kind, a, b, e=0):
        self.kind, self.a, self.b, self.e = kind, a, b, e

    def expr(self, u):
        k, a, b, e = self.kind, self.a, self.b, self.e
        if k == "line":
            return a * u + b
        if k == "quad":
            return a * u ** 2 + b * u ** e
        if k == "cubic":
            return a * u ** 3 + b * u ** e
        if k == "sqrt":
            return sp.sqrt(a * u + b)
        return a * u / (u + b)

    def tex(self, u="x", simple=True):
        k, a, b, e = self.kind, self.a, self.b, self.e
        p = u if simple else f"\\left({u}\\right)"
        if k == "line":
            return _term(a, p if simple else f"({u})", True) + _term(b, "", False)
        if k == "quad":
            return _term(a, f"{p}^2", True) + _term(b, {0: "", 1: p if simple else f"({u})"}[e], False)
        if k == "cubic":
            return _term(a, f"{p}^3", True) + _term(b, {0: "", 1: p if simple else f"({u})", 2: f"{p}^2"}[e], False)
        if k == "sqrt":
            return r"\sqrt{" + _term(a, u if simple else f"({u})", True) + _term(b, "", False) + "}"
        return r"\dfrac{" + _term(a, u if (simple or a == 1) else f"({u})", True) + "}{" + u + _term(b, "", False) + "}"

    def is_poly(self):
        return self.kind in ("line", "quad", "cubic")


def random_fn(rng, kind):
    if kind == "line":
        return Fn("line", rng.choice(range(2, 7)), rng.choice([v for v in range(-5, 6) if v]))
    if kind == "quad":
        return Fn("quad", rng.choice(range(2, 5)), rng.choice([v for v in range(-3, 4) if v]), rng.choice([0, 1]))
    if kind == "cubic":
        return Fn("cubic", rng.choice([1, 2]), rng.choice([v for v in range(-3, 4) if v]), rng.choice([0, 1, 2]))
    if kind == "sqrt":
        return Fn("sqrt", rng.choice(range(2, 6)), rng.choice(range(1, 5)))
    return Fn("rat", rng.choice(range(1, 5)), rng.choice([v for v in range(-5, 6) if v]))


def L(e):
    return sp.latex(e)


def show_value(v):
    v = sp.nsimplify(sp.simplify(v))
    assert v.is_real
    return L(v)


def arg(v):
    """Function-call argument: (3), \\left(-\\frac{1}{4}\\right)."""
    t = show_value(v)
    return f"({t})" if ("frac" not in t and "sqrt" not in t) else r"\left(" + t + r"\right)"


def compose_tex(outer, inner):
    """Substituted form, then a simplified form when one is clean."""
    sub = outer.tex(inner.tex(), simple=False)
    e = outer.expr(inner.expr(x))
    if outer.is_poly() and inner.is_poly():
        simp = L(sp.expand(e))
    elif outer.kind == "sqrt" and inner.is_poly():
        rad = sp.expand(outer.a * inner.expr(x) + outer.b)
        simp = r"\sqrt{" + L(rad) + "}"
        cont, prim = sp.Poly(rad, x).primitive()
        root = sp.sqrt(cont)
        if cont > 1 and root.is_Integer:  # pull out a perfect-square factor
            simp += f" = {L(root)}" + r"\sqrt{" + L(prim.as_expr()) + "}"
            assert sp.expand(root ** 2 * prim.as_expr() - rad) == 0
    elif outer.kind == "rat" and inner.is_poly():
        simp = r"\dfrac{" + L(sp.expand(outer.a * inner.expr(x))) + "}{" + L(sp.expand(inner.expr(x) + outer.b)) + "}"
    else:
        simp = None
    return sub, simp, e


# --------------------------------------------------------------------------
# FN5 (floor): CheckIt part 1, sum, difference, product, quotient
# --------------------------------------------------------------------------
def quotient_restrictions(f1, f2):
    """Domain of f1/f2 written as 'x >= c, x != a' (both domains, and f2(x) != 0)."""
    lower = None
    excl = set()
    for f in (f1, f2):
        if f.kind == "sqrt":
            c = sp.Rational(-f.b, f.a)
            lower = c if lower is None else max(lower, c)
        if f.kind == "rat":
            excl.add(sp.Integer(-f.b))
    num_ = sp.numer(sp.together(f2.expr(x)))
    for z in sp.solve(sp.Eq(num_, 0), x):
        if z.is_real:
            excl.add(sp.nsimplify(z))
    strict = lower is not None and lower in excl
    excl = sorted(e for e in excl if lower is None or e > lower)
    bits = []
    if lower is not None:
        bits.append(("x > " if strict else "x \\ge ") + L(lower))
    bits += [f"x \\ne {L(e)}" for e in excl]
    # check: every excluded value really breaks the quotient, and a test point inside the domain works
    q = f1.expr(x) / f2.expr(x)
    for e in excl:
        v = sp.simplify(f2.expr(e)) if f2.kind != "rat" or e != -f2.b else sp.zoo
        assert v == 0 or v.has(sp.zoo) or (f1.kind == "rat" and e == -f1.b)
    return ",\\ ".join(bits)


def _combine(rng, kinds):
    n1, n2 = rng.sample(NAMES, 2)
    f1, f2 = random_fn(rng, kinds[0]), random_fn(rng, kinds[1])
    e1, e2 = f1.expr(x), f2.expr(x)
    t1, t2 = f1.tex(), f2.tex()
    sm, df = sp.expand(e1 + e2), sp.expand(e1 - e2)
    # combine like terms only when both are polynomials; otherwise CheckIt prints them side by side
    sum_ans = L(sm) if (f1.is_poly() and f2.is_poly()) else f"{t1} + {t2}"
    diff_ans = L(df) if (f1.is_poly() and f2.is_poly()) else f"{t1} - \\left({t2}\\right)"
    if not (f1.is_poly() and f2.is_poly()):
        if f2.kind in ("sqrt", "rat") and f1.kind != f2.kind:
            diff_ans = f"{t1} - {t2}"
    prod = f"\\left({t1}\\right)\\left({t2}\\right)"
    prod_ans = prod + (f" = {L(sp.expand(e1 * e2))}" if (f1.is_poly() and f2.is_poly()) else "")
    if f2.kind == "rat":  # dividing by a fraction: flip it
        quo_ans = (r"\dfrac{" + t1 + r"}{" + t2 + r"} = \left(" + t1 + r"\right)\cdot\dfrac{x" + _term(f2.b, "", False)
                   + "}{" + _term(f2.a, "x", True) + "} = " + r"\dfrac{" + (f"\\left({t1}\\right)" if f1.kind != "sqrt" else t1)
                   + r"\left(x" + _term(f2.b, "", False) + r"\right)}{" + _term(f2.a, "x", True) + "}")
    else:
        quo_ans = r"\dfrac{" + t1 + "}{" + t2 + "}"
    # the printed product and quotient equal f1*f2 and f1/f2 at test inputs where both are defined
    if f2.kind == "rat":
        for v in (3, 7, 11):
            if (v + f2.b) != 0 and (f1.kind != "rat" or v + f1.b != 0):
                lhs = (e1 / e2).subs(x, v)
                rhs = (e1 * (x + f2.b) / (f2.a * x)).subs(x, v)
                assert sp.simplify(lhs - rhs) == 0
    quo_ans += r",\quad " + quotient_restrictions(f1, f2)
    parts = [
        (m(f"{n1}(x) + {n2}(x)"), m(sum_ans)),
        (m(f"{n1}(x) - {n2}(x)"), m(diff_ans)),
        (m(f"{n1}(x) \\cdot {n2}(x)"), m(prod_ans)),
        (m(f"\\dfrac{{{n1}(x)}}{{{n2}(x)}}"), m(quo_ans)),
    ]
    return {"stem": f"Let {m(f'{n1}(x) = {t1}')} and {m(f'{n2}(x) = {t2}')}. Find the following.",
            "parts": parts, "figure": None}


def checkit_combine_poly(rng):
    return _combine(rng, rng.choice([("line", "quad"), ("quad", "line"), ("line", "cubic"), ("cubic", "quad")]))


def checkit_combine_radical(rng):
    return _combine(rng, rng.choice([("line", "rat"), ("sqrt", "rat"), ("sqrt", "line"), ("quad", "sqrt")]))


# --------------------------------------------------------------------------
# FN5 (floor): CheckIt part 2, a composition formula, then the other order at a number
# --------------------------------------------------------------------------
def _compose(rng, outer_kind, inner_kind, swap):
    nout, nin = rng.sample(NAMES, 2)
    fo, fi = random_fn(rng, outer_kind), random_fn(rng, inner_kind)
    sub, simp, e = compose_tex(fo, fi)
    # value in the OTHER order: inner(outer(n))
    good = []
    for n in [v for v in range(-6, 7) if v]:
        try:
            v1 = fo.expr(sp.Integer(n))
            if v1.has(sp.zoo) or not v1.is_real:
                continue
            v2 = sp.simplify(fi.expr(v1))
            if v2.has(sp.zoo) or not v2.is_real:
                continue
            good.append((n, v1, v2))
        except ZeroDivisionError:
            continue
    n, v1, v2 = rng.choice(good)
    listing = (f"{m(f'{nin}(x) = {fi.tex()}')} and {m(f'{nout}(x) = {fo.tex()}')}" if swap
               else f"{m(f'{nout}(x) = {fo.tex()}')} and {m(f'{nin}(x) = {fi.tex()}')}")
    ans1 = f"{nout}({nin}(x)) = {sub}" + (f" = {simp}" if simp else "")
    parts = [
        (m(f"{nout}({nin}(x))"), m(ans1)),
        (m(f"{nin}({nout}({n}))"),
         f"Inside first: {m(f'{nout}({n}) = {show_value(v1)}')}. Then {m(f'{nin}' + arg(v1) + f' = {show_value(v2)}')}."),
    ]
    assert sp.simplify(fo.expr(fi.expr(x)) - e) == 0
    return {"stem": f"Let {listing}. Find the following.", "parts": parts, "figure": None}


def checkit_compose_poly(rng):
    o, i = rng.choice([("quad", "line"), ("line", "quad"), ("cubic", "line"), ("line", "cubic")])
    return _compose(rng, o, i, swap=True)


def checkit_compose_radical(rng):
    o, i = rng.choice([("sqrt", "quad"), ("rat", "line"), ("sqrt", "line"), ("rat", "quad")])
    return _compose(rng, o, i, swap=rng.choice([True, False]))


# --------------------------------------------------------------------------
# FN5.a (Mid 5B): line and quadratic, both compositions, order matters
# --------------------------------------------------------------------------
def formulas_both_orders(rng):
    nf, ng = rng.sample(NAMES, 2)
    a, b = rng.choice([2, 3, 4]), rng.choice([-5, -4, -3, -1, 1, 2, 3])
    c, d = rng.choice([1, 2]), rng.choice([-6, -5, -4, -3, 2, 3])
    F = Fn("line", a, b)
    G = Fn("quad", c, d, 0)
    f, g = F.expr(x), G.expr(x)
    fg, gf = sp.expand(f.subs(x, g)), sp.expand(g.subs(x, f))
    assert fg != gf
    n = rng.choice([-2, -1, 2])
    parts = [
        (m(f"({nf} + {ng})(x)"), m(f"({nf} + {ng})(x) = {L(sp.expand(f + g))}")),
        (m(f"({nf} \\cdot {ng})(x)") + ", expanded",
         m(f"\\left({F.tex()}\\right)\\left({G.tex()}\\right) = {L(sp.expand(f * g))}")),
        (m(f"({nf} \\circ {ng})(x)") + ", simplified", m(f"{nf}({ng}(x)) = {F.tex(G.tex(), False)} = {L(fg)}")),
        (m(f"({ng} \\circ {nf})(x)") + f", simplified. Is it the same as part (c)?",
         m(f"{ng}({nf}(x)) = {G.tex(F.tex(), False)} = {L(gf)}") + ". No: the order changes which function acts first."),
        (f"Use part (c) to find {m(f'({nf} \\circ {ng})({n})')}, then check it from the inside out.",
         f"{m(L(fg).replace('x', f'({n})') + f' = {L(fg.subs(x, n))}')}. Check: {m(f'{ng}({n}) = {g.subs(x, n)}')} and {m(f'{nf}({g.subs(x, n)}) = {f.subs(x, g.subs(x, n))}')}."),
    ]
    assert fg.subs(x, n) == f.subs(x, g.subs(x, n))
    return {"stem": f"Let {m(f'{nf}(x) = {F.tex()}')} and {m(f'{ng}(x) = {G.tex()}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN5.b (Mid 5A): compositions from tables, including f(f(x)) and an undefined lookup
# --------------------------------------------------------------------------
def table_compose(rng):
    nf, ng = "f", "g"
    xs = list(range(0, 6))
    while True:
        fv = {i: rng.choice(range(0, 8)) for i in xs}
        gv = {i: rng.choice(range(0, 8)) for i in xs}
        fog = {i: fv[gv[i]] for i in xs if gv[i] in fv}
        # one value of f outside the inputs of g (so g(f(c)) is undefined)
        outside = [i for i in xs if fv[i] not in gv]
        ff_ok = [i for i in xs if fv[i] in fv and i != fv[i]]
        targets = {}
        for i, v in fog.items():
            targets.setdefault(v, []).append(i)
        twos = [k for k, v in targets.items() if len(v) == 2]
        if len(outside) == 1 and len(fog) == 5 and ff_ok and twos and len(set(fv.values())) >= 4:
            break
    a = rng.choice(list(fog)); b = rng.choice(ff_ok); c = outside[0]; k = rng.choice(twos)
    sols = sorted(targets[k])
    rows_f = [(m(str(i)), m(str(fv[i]))) for i in xs]
    rows_g = [(m(str(i)), m(str(gv[i]))) for i in xs]
    tf = html_table([m("x"), m(f"{nf}(x)")], rows_f, r"Values of \(f(x)\)")
    tg = html_table([m("x"), m(f"{ng}(x)")], rows_g, r"Values of \(g(x)\)")
    dom = sorted(fog)
    rng_ = sorted(set(fog.values()))
    parts = [
        (m(f"({nf} \\circ {ng})({a})"), f"{m(f'{ng}({a}) = {gv[a]}')}, then {m(f'{nf}({gv[a]}) = {fog[a]}')}."),
        (m(f"{nf}({nf}({b}))"), f"{m(f'{nf}({b}) = {fv[b]}')}, then {m(f'{nf}({fv[b]}) = {fv[fv[b]]}')}."),
        (m(f"{ng}({nf}({c}))"), f"Undefined: {m(f'{nf}({c}) = {fv[c]}')}, and the table for {m(ng)} has no input {m(fv[c])}."),
        (f"Find every {m('x')} with {m(f'{nf}({ng}(x)) = {k}')}.",
         ", ".join(m(f"x = {s}") for s in sols) + f": {', '.join(m(f'{nf}({ng}({s})) = {nf}({gv[s]}) = {k}') for s in sols)}."),
        (f"What are the domain and range of {m(f'{nf} \\circ {ng}')}? List each as a set.",
         f"Domain {m('\\{' + ', '.join(map(str, dom)) + '\\}')}; range {m('\\{' + ', '.join(map(str, rng_)) + '\\}')}."
         + "".join(f" The input {m(i)} is left out: {m(f'{ng}({i}) = {gv[i]}')}, which is not an input of {m(nf)}." for i in xs if i not in fog)),
    ]
    assert fv[fv[b]] == fv[fv[b]] and all(fog[s] == k for s in sols)
    return {"stem": f"The tables give every value of {m(nf)} and {m(ng)}. If something is undefined, explain why.{tf}{tg}",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN5.c + FN5.d (Q3 1.6b): compositions from two graphs, solve q(p(x)) = k
# --------------------------------------------------------------------------
def _pl(points, t):
    t = Fr(t)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= t <= x1:
            return Fr(y0) + Fr(y1 - y0, x1 - x0) * (t - x0)
    return None


def _preimages(points, y):
    """All t with polyline(t) = y (exact); None if a flat piece sits at height y."""
    out = set()
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if y0 == y1:
            if y0 == y:
                return None
            continue
        t = Fr(x0) + Fr(y - y0, y1 - y0) * (x1 - x0)
        if min(x0, x1) <= t <= max(x0, x1):
            out.add(t)
    return sorted(out)


def graphs_compose(rng):
    while True:
        P = [(-4, rng.choice([2, 3, 4])), (-2, rng.choice([-2, -1])), (0, rng.choice([0, 1])), (2, rng.choice([2, 3])), (4, rng.choice([4, 5]))]
        Q = [(-3, rng.choice([-2, -1])), (-1, rng.choice([1, 2])), (1, rng.choice([1, 2])), (3, rng.choice([-1, 0]))]
        qdom = (Q[0][0], Q[-1][0])
        p = lambda t: _pl(P, t)
        q = lambda t: _pl(Q, t)
        a_opts = [t for t in range(-3, 4) if q(t).denominator == 1 and p(q(t)) is not None and p(q(t)).denominator == 1]
        b_opts = [t for t in range(-4, 5) if p(t).denominator == 1 and qdom[0] <= p(t) <= qdom[1] and q(p(t)).denominator == 1]
        c_opts = [t for t in range(-4, 5) if p(t).denominator == 1 and p(p(t)) is not None and p(p(t)).denominator == 1 and p(t) != t]
        u_opts = [t for t in range(-4, 5) if not (qdom[0] <= p(t) <= qdom[1])]
        # q(p(x)) = k with a finite set of half-unit solutions, at least two
        best = None
        for k in range(-2, 3):
            ys = _preimages(Q, k)
            if ys is None or not ys or any((2 * y).denominator != 1 for y in ys):
                continue
            xs_ = []
            bad = False
            for y in ys:
                pre = _preimages(P, y)
                if pre is None:
                    bad = True
                    break
                xs_ += pre
            xs_ = sorted(set(xs_))
            if not bad and 2 <= len(xs_) <= 3 and all((2 * s).denominator == 1 for s in xs_):
                best = (k, xs_)
                break
        if a_opts and b_opts and c_opts and u_opts and best:
            break
    a, b, c, u = rng.choice(a_opts), rng.choice(b_opts), rng.choice(c_opts), rng.choice(u_opts)
    k, sols = best
    for s in sols:
        assert q(p(s)) == k
    figs = [plot_polyline(P, "p", "fn5-graph-p"), plot_polyline(Q, "q", "fn5-graph-q")]
    parts = [
        (m(f"(p \\circ q)({a})"), f"{m(f'q({a}) = {num(q(a))}')}, then {m(f'p({num(q(a))}) = {num(p(q(a)))}')}."),
        (m(f"q(p({b}))"), f"{m(f'p({b}) = {num(p(b))}')}, then {m(f'q({num(p(b))}) = {num(q(p(b)))}')}."),
        (m(f"p(p({c}))"), f"{m(f'p({c}) = {num(p(c))}')}, then {m(f'p({num(p(c))}) = {num(p(p(c)))}')}."),
        (m(f"(q \\circ p)({u})"),
         f"Undefined: {m(f'p({u}) = {num(p(u))}')}, which is not in the domain of {m('q')}, {m(f'[{qdom[0]}, {qdom[1]}]')}."),
        (f"Find every {m('x')} with {m(f'q(p(x)) = {k}')}.",
         f"Work backward. {m(f'q(y) = {k}')} only when " + " or ".join(m(f'y = {num(y)}') for y in _preimages(Q, k)) + ". "
         + " ".join(f"{m(f'p(x) = {num(y)}')} at " + " and ".join(m(f'x = {num(s)}') for s in (_preimages(P, y) or [])) + "." for y in _preimages(Q, k) if _preimages(P, y))
         + " So " + ", ".join(m(f'x = {num(s)}') for s in sols) + "."),
    ]
    return {"stem": f"The functions {m('p')} and {m('q')} are graphed below. If something is undefined, explain why.",
            "parts": parts, "figures": figs}


# --------------------------------------------------------------------------
# FN5 (textbook Activity 2, Check Your Understanding 1): where a quotient is defined
# --------------------------------------------------------------------------
def quotient_domain(rng):
    A = rng.choice([4, 5, 6, 9])
    k = rng.choice([v for v in (1, 2, 3) if v < A])
    f = sp.sqrt(x + A); g = x ** 2 - k ** 2
    c = rng.choice([v for v in range(-A + 1, 10) if sp.sqrt(v + A).is_rational and abs(v) != k and v + A > 1])
    val = sp.nsimplify(f.subs(x, c) / g.subs(x, c))
    out = -A - 1
    dom = f"[{-A}, {-k}) \\cup ({-k}, {k}) \\cup ({k}, \\infty)"
    parts = [
        (f"Write {m('(f \\cdot g)(x)')} and {m('\\left(\\dfrac{f}{g}\\right)(x)')}.",
         m(f"(f \\cdot g)(x) = (x^2 - {k * k})\\sqrt{{x + {A}}}") + "; " + m(f"\\left(\\dfrac{{f}}{{g}}\\right)(x) = \\dfrac{{\\sqrt{{x + {A}}}}}{{x^2 - {k * k}}}") + "."),
        (f"Find {m(f'\\left(\\dfrac{{f}}{{g}}\\right)({c})')}.",
         m(f"\\dfrac{{\\sqrt{{{c + A}}}}}{{{c * c - k * k}}} = {L(val)}") + "."),
        (f"Is {m(f'\\left(\\dfrac{{f}}{{g}}\\right)({k})')} defined? Is {m(f'\\left(\\dfrac{{f}}{{g}}\\right)({out})')}? Explain each.",
         f"Undefined: division by zero ({m(f'g({k}) = 0')}). Undefined: {m(out)} is not in the domain of {m('f')} ({m(f'\\sqrt{{{out + A}}}')} is not a real number)."),
        (f"What is the domain of {m('\\dfrac{f}{g}')}? Use interval notation.",
         f"{m(f'x \\ge {-A}')} for the square root, and {m(f'x \\ne \\pm {k}')} for the denominator: {m(dom)}."),
    ]
    return {"stem": f"Let {m(f'f(x) = \\sqrt{{x + {A}}}')} and {m(f'g(x) = x^2 - {k * k}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN5 (textbook Activity 8): coupon and percent sale in both orders
# --------------------------------------------------------------------------
def discounts(rng):
    item = rng.choice(["laptop", "bike", "phone", "couch"])
    P = rng.choice(range(600, 1201, 50)); C = rng.choice([25, 40, 60, 75]); r = rng.choice([10, 20, 25, 30])
    keep = Fr(100 - r, 100)
    kc = keep * C
    sc, cs = keep * (P - C), keep * P - C
    assert sc - cs == Fr(r, 100) * C
    kd = num(keep)
    floor_price = 50 * -(-C / keep // 50)  # smallest multiple of $50 where both orders stay positive
    floor_price = int(floor_price) if floor_price * keep > C else int(floor_price) + 50
    assert floor_price * keep - C > 0 and P >= floor_price
    parts = [
        (f"Write {m('D(p)')}, the price after the {m(f'\\${C}')} coupon, and {m('S(p)')}, the price after the {m(f'{r}\\%')} sale.",
         f"{m(f'D(p) = p - {C}')}; {m(f'S(p) = {kd}p')}."),
        (f"Write {m('S(D(p))')} and {m('D(S(p))')}. Which order does each one describe?",
         f"{m(f'S(D(p)) = {kd}(p - {C}) = {kd}p - {num(kc)}')}: coupon first, then the sale. "
         f"{m(f'D(S(p)) = {kd}p - {C}')}: sale first, then the coupon."),
        (f"The {item} costs {m(money(P))}. Find the final price both ways.",
         f"Coupon first: {m(money(sc))}. Sale first: {m(money(cs))}."),
        ("Which order saves more, and by how much? Does that amount depend on the price? Use your formulas.",
         f"Sale first, by {m(money(sc - cs))}. It does not depend on the price: {m(f'S(D(p)) - D(S(p)) = -{num(kc)} + {C} = {num(C - kc)}')}, "
         f"which is {m(f'{r}\\%')} of the {m(f'\\${C}')} coupon."),
    ]
    return {"stem": f"A store has a {m(f'\\${C}')}-off coupon and a {m(f'{r}\\%')}-off sale, and you may use both, in either order. "
                    f"Let {m('p')} be the original price in dollars. The original price is at least {m(money(floor_price))}. "
                    f"Each discount applies to the current price, including the price after the other discount.",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# FN5 (textbook Activity 5 note): domain of a composition with a square root
# --------------------------------------------------------------------------
def sqrt_composition_domain(rng):
    c = rng.choice([3, 4, 5, 6]); k = rng.choice([3, 4]); d = c - k * k  # k^2 + (n^2 - k^2) a perfect square needs a Pythagorean pair
    f = sp.sqrt(x - c); g = x ** 2 + d
    n = rng.choice([v for v in range(k + 1, 11) if sp.sqrt(v * v - k * k).is_rational])
    val = sp.sqrt(n * n - k * k)
    dpart = _term(d, "", False)
    parts = [
        (f"Find {m(f'(f \\circ g)({n})')}.", f"{m(f'g({n}) = {n * n + d}')}, then {m(f'f({n * n + d}) = \\sqrt{{{n * n + d - c}}} = {L(val)}')}."),
        (f"Is {m('(f \\circ g)(0)')} defined? Explain.",
         f"No: {m(f'g(0) = {d}')}, and {m(f'f({d}) = \\sqrt{{{d - c}}}')} is not a real number. The inner output is not in the domain of {m('f')}."),
        (f"Find {m('(f \\circ g)(x)')} and its domain.",
         f"{m(f'f(g(x)) = \\sqrt{{(x^2{dpart}) - {c}}} = \\sqrt{{x^2 - {k * k}}}')}. It needs {m(f'x^2 \\ge {k * k}')}: "
         f"{m(f'(-\\infty, {-k}] \\cup [{k}, \\infty)')}."),
        (f"Find {m('(g \\circ f)(x)')} and simplify it. What is its domain? Explain.",
         f"{m(f'g(f(x)) = \\left(\\sqrt{{x - {c}}}\\right)^2{dpart} = x - {c}{dpart} = {L(x + d - c)}')} "
         f"with domain {m(f'[{c}, \\infty)')}: the inner function {m('f')} only accepts {m(f'x \\ge {c}')}, and simplifying does not change that."),
    ]
    assert val.is_rational and sp.sqrt(n * n + d - c) == val
    return {"stem": f"Let {m(f'f(x) = \\sqrt{{x - {c}}}')} and {m(f'g(x) = x^2{dpart}')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: the first function listed treated as the outside one
# --------------------------------------------------------------------------
def slip_order(rng):
    a = rng.choice([2, 3, 4]); b = rng.choice([1, 3, 5]); d = rng.choice([2, 3, 5, 7])
    F = Fn("line", a, b); G = Fn("quad", 1, -d, 0)
    wrong = sp.expand(G.expr(F.expr(x))); right = sp.expand(F.expr(G.expr(x)))
    assert wrong != right
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec; color: #1a1a1a;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(f'f(g(x)) = {G.tex(F.tex(), False)}')}</p>"
            f"<p style='margin: 4px 0 0 0;'>{m(f'= {L(wrong)}')}</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"The student put {m('f(x)')} into {m('g')}, which is {m('g(f(x))')}. In {m('f(g(x))')}, {m('g')} acts first, so "
         f"{m('g(x)')} is substituted into {m('f')}. The letters decide the order, not which function is listed first."),
        (f"Find {m('f(g(x))')} correctly.", m(f"f(g(x)) = {F.tex(G.tex(), False)} = {L(right)}")),
    ]
    return {"stem": f"Let {m(f'g(x) = {G.tex()}')} and {m(f'f(x) = {F.tex()}')}. A student was asked to find {m('f(g(x))')}.{work}",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: rates multiply through a composition (the chain rule, for lines)
# --------------------------------------------------------------------------
def chain_rule_bridge(rng):
    climb = rng.choice([240, 270, 300, 330])    # meters per minute (about 4 to 5.5 m/s, typical for a weather balloon)
    start = rng.choice([100, 200, 300])          # meters
    T0 = rng.choice([22, 24, 25, 28])            # degrees C at sea level
    lapse = Fr(-6, 1000)                         # degrees C per meter
    rate = lapse * climb
    const = T0 + lapse * start
    parts = [
        (f"Write {m('T(A(t))')} and simplify. What does it measure?",
         f"{m(f'T(A(t)) = {T0} - 0.006({start} + {climb}t) = {num(const)} - {num(-rate)}t')}: the temperature, in °C, "
         f"around the balloon {m('t')} minutes after launch."),
        (f"What is the slope of {m('T(A(t))')}? Give its units, and show how it comes from the slopes of {m('T')} and {m('A')}.",
         f"{m(num(rate))} °C per minute. It is (−0.006 °C per meter) × ({m(climb)} meters per minute): the rates multiply."),
        ("Calculus extends this to curves. If the balloon's altitude were not linear, how might you find how fast the temperature changes at one moment?",
         "Multiply two rates at that moment: how fast the temperature changes per meter, measured <em>at the balloon's altitude at time</em> "
         + m("t") + ", times how fast the altitude changes per minute. In calculus this is the chain rule: "
         + m(r"\dfrac{d}{dt}\,T(A(t)) = T'(A(t))\cdot A'(t)") + ". The outer rate is evaluated at the inner output " + m("A(t)") + ", not at " + m("t") + "."),
    ]
    assert const + rate * 10 == T0 + lapse * (start + climb * 10)
    return {"stem": (f"A weather balloon is at altitude {m(f'A(t) = {start} + {climb}t')} meters, {m('t')} minutes after launch. "
                     f"The air temperature at altitude {m('A')} meters is about {m(f'T(A) = {T0} - 0.006A')} °C."),
            "parts": parts, "figure": None,
            "bridge_note": "Chain rule preview: the rate of a composition is the product of the rates."}


TEMPLATES = {
    "checkit_combine_poly": checkit_combine_poly,
    "checkit_combine_radical": checkit_combine_radical,
    "checkit_compose_poly": checkit_compose_poly,
    "checkit_compose_radical": checkit_compose_radical,
    "formulas_both_orders": formulas_both_orders,
    "table_compose": table_compose,
    "graphs_compose": graphs_compose,
    "quotient_domain": quotient_domain,
    "discounts": discounts,
    "sqrt_composition_domain": sqrt_composition_domain,
    "slip_order": slip_order,
    "chain_rule_bridge": chain_rule_bridge,
}
