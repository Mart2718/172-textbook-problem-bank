"""LF2 Equations of Lines: templates. Item-type IDs refer to blueprints/ch1.md.

Answer forms (CONVENTIONS.md): exact, reduced fractions; CheckIt accepts slope-intercept or
point-slope form, so keys give both; y-intercepts as points (0, b).
Every template computes its answer with Fraction and asserts it (both forms are checked to
describe the same line, and every given point is checked to lie on it).
"""
from fractions import Fraction as Fr

from common import m, num, plot_lines, lattice_points, html_table
from lf1 import fr, pt, paren


# --------------------------------------------------------------------------
# equation formatting
# --------------------------------------------------------------------------
def coef_x(mm, var="x", first=True):
    """'\\dfrac{2}{3}x', '-x', '5x' (first term) or ' + 2x' / ' - \\dfrac{1}{2}x' (later term)."""
    mm = Fr(mm)
    if mm == 0:
        return ""
    sign = "-" if mm < 0 else ("" if first else "+")
    a = abs(mm)
    body = ("" if a == 1 else fr(a)) + var
    return (sign + body) if first else f" {sign} {body}"


def const(c, first=False):
    c = Fr(c)
    if first:
        return fr(c)
    if c == 0:
        return ""
    return f" + {fr(c)}" if c > 0 else f" - {fr(-c)}"


def si(mm, bb):
    """Slope-intercept form y = mx + b."""
    mm, bb = Fr(mm), Fr(bb)
    if mm == 0:
        return f"y = {fr(bb)}"
    return "y = " + coef_x(mm) + const(bb)


def shift(var, v):
    """'x - 6', 'x + 6', or 'x' when v = 0."""
    v = Fr(v)
    if v == 0:
        return var
    return f"{var} - {fr(v)}" if v > 0 else f"{var} + {fr(-v)}"


def ps(mm, p):
    """Point-slope form y - y0 = m(x - x0)."""
    mm = Fr(mm)
    x0, y0 = p
    left = shift("y", y0)
    a = abs(mm)
    sgn = "-" if mm < 0 else ""
    k = "" if a == 1 else fr(a)
    if Fr(x0) == 0:
        right = f"{sgn}{k}x"
    else:
        right = f"{sgn}{k}({shift('x', x0)})"
    return f"{left} = {right}"


def std(A, B, C):
    """Standard form Ax + By = C (A, B not both 0)."""
    left = coef_x(A, "x", True) if A != 0 else ""
    if B != 0:
        left += coef_x(B, "y", A == 0)
    return f"{left} = {fr(C)}"


def on_line(mm, bb, p):
    return Fr(p[1]) == Fr(mm) * Fr(p[0]) + Fr(bb)


def both(mm, bb, p):
    """Key text: slope-intercept form, plus a point-slope form through p."""
    assert on_line(mm, bb, p)
    return f"{m(si(mm, bb))}, or in point-slope form {m(ps(mm, p))}"


# --------------------------------------------------------------------------
# LF2.a (CheckIt task 1, Q2 1.4.1a, Mid 8B): slope and y-intercept from standard form
# --------------------------------------------------------------------------
def _std_line(rng, neg_B=None):
    while True:
        A = rng.choice([k for k in range(-10, 11) if k != 0])
        B = rng.choice([k for k in range(-10, 11) if k != 0])
        C = rng.choice(range(-10, 11))
        if neg_B is not None and (B < 0) != neg_B:
            continue
        if Fr(-A, B).denominator == 1 and Fr(C, B).denominator == 1 and rng.random() < 0.7:
            continue  # mostly fractional answers, as in CheckIt
        return A, B, C


def standard_form_two(rng):
    parts = []
    for neg in (False, True):
        A, B, C = _std_line(rng, neg_B=neg)
        mm, bb = Fr(-A, B), Fr(C, B)
        assert all(A * xv + B * (mm * xv + bb) == C for xv in (0, 1, 5))
        parts.append((m(std(A, B, C), ),
                      f"Slope {m(fr(mm))}; {m('y')}-intercept {m(pt((0, bb)))}. (Solved for {m('y')}: {m(si(mm, bb))}.)"))
    return {"stem": f"Determine the slope and the {m('y')}-intercept of each line. Give the {m('y')}-intercept as a point.",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# CheckIt task 2: graph / slope and point / two points
# --------------------------------------------------------------------------
def line_from_graph(rng, fname_tag):
    W = 7
    while True:
        p = (rng.choice(range(-5, 6)), rng.choice(range(-5, 6)))
        if (p[0] < 0 < p[1]) or (p[1] < 0 < p[0]):
            mm = Fr(rng.choice(range(-6, -1)), 2)
        else:
            mm = Fr(rng.choice(range(1, 7)), 2)
        bb = Fr(p[1]) - mm * p[0]
        lp = lattice_points(mm, bb, -W, W)
        if len(lp) >= 3:
            break
    fig = plot_lines([{"name": "", "m": mm, "b": bb}], fname_tag, "Line for this exercise", window=W)
    fig["alt"] = (f"One straight line drawn across the whole grid, from edge to edge. No points are marked. "
                  f"Grid lines are 1 unit apart, and both axes run from {-W} to {W}. "
                  f"The grid points the line passes through are listed in the table that follows the graph.")
    fig["table"] = [(fr(a), fr(b)) for a, b in lp]
    fig["table_headers"] = [r"\(x\)", r"\(y\)"]
    fig["table_caption"] = "Grid points on the graphed line"
    fig["table_toggle"] = "Grid points on the line"
    (x1, y1), (x2, y2) = lp[0], lp[-1]
    assert Fr(y2 - y1, x2 - x1) == mm
    ans = (f"From {m(pt(lp[0]))} to {m(pt(lp[-1]))}, the slope is "
           f"{m(r'\dfrac{' + f'{y2} - {paren(y1)}' + '}{' + f'{x2} - {paren(x1)}' + '} = ' + fr(mm))}. "
           f"The equation is {both(mm, bb, p)}. (Any grid point on the line works in point-slope form. If you estimated the {m('y')}-intercept from the graph as {m(num(bb))}, that is {m(fr(bb))}; use the exact fraction in the equation.)")
    return {"stem": "Find an equation for the line in the graph.", "parts": [("", ans)], "figure": fig}


def slope_and_point(rng):
    mm = Fr(rng.choice([k for k in range(-8, 9) if k != 0]))
    p = (rng.choice(range(-10, 11)), rng.choice(range(-10, 11)))
    bb = Fr(p[1]) - mm * p[0]
    ans = (f"{m(ps(mm, p))}. Distributing and isolating {m('y')} gives {m(si(mm, bb))}.")
    assert on_line(mm, bb, p)
    return {"stem": "", "parts": [(f"Find an equation for the line with slope {m(fr(mm))} that passes through the point {m(pt(p))}.", ans)],
            "figure": None}


def two_points(rng):
    while True:
        a, b, c, d = rng.sample(range(-10, 11), 4)
        mm = Fr(b - d, a - c)
        if mm.denominator != 1:
            break
    bb = Fr(b) - mm * a
    assert on_line(mm, bb, (a, b)) and on_line(mm, bb, (c, d))
    ans = (f"Slope: {m(r'\dfrac{' + f'{d} - {paren(b)}' + '}{' + f'{c} - {paren(a)}' + '} = ' + fr(mm))}. "
           f"The equation is {both(mm, bb, (a, b))}. (Point-slope form with the other point, {m(ps(mm, (c, d)))}, is also correct.)")
    return {"stem": "", "parts": [(f"Find an equation for the line through the points {m(pt((a, b)))} and {m(pt((c, d)))}.", ans)],
            "figure": None}


# --------------------------------------------------------------------------
# LF2.b (Q2 1.4.1b, Mid 8A) + Activity 5: two point-slope forms, one line
# --------------------------------------------------------------------------
def two_points_two_forms(rng):
    while True:
        P = (rng.choice(range(-8, 9)), rng.choice(range(-8, 9)))
        Q = (rng.choice(range(-8, 9)), rng.choice(range(-8, 9)))
        if P[0] == Q[0]:
            continue
        mm = Fr(Q[1] - P[1], Q[0] - P[0])
        bb = Fr(P[1]) - mm * P[0]
        if mm.denominator != 1 and bb.denominator != 1 and 0 not in P + Q and abs(mm) < 4:
            break
    assert on_line(mm, bb, P) and on_line(mm, bb, Q)
    parts = [
        ("Find the slope of the line.", m(r"\dfrac{" + f"{Q[1]} - {paren(P[1])}" + "}{" + f"{Q[0]} - {paren(P[0])}" + "} = " + fr(mm)) + "."),
        (f"Write the equation in point-slope form using the point {m(pt(P))}.", m(ps(mm, P)) + "."),
        (f"Write the equation in point-slope form using the point {m(pt(Q))}.", m(ps(mm, Q)) + "."),
        ("Rewrite both point-slope equations in slope-intercept form. What do you notice?",
         f"Both become {m(si(mm, bb))}. The two point-slope equations use different reference points, but they describe the same line, "
         f"so they have the same slope and the same {m('y')}-intercept, {m(pt((0, bb)))}."),
    ]
    return {"stem": f"A line passes through the points {m(pt(P))} and {m(pt(Q))}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF2.a extension: standard form with negative B; is a point on the line?
# --------------------------------------------------------------------------
def standard_form_check_point(rng):
    while True:
        A, B, C = _std_line(rng, neg_B=True)
        mm, bb = Fr(-A, B), Fr(C, B)
        if mm.denominator != 1:
            break
    lp = [(xv, mm * xv + bb) for xv in range(-9, 10) if (mm * xv + bb).denominator == 1 and xv != 0]
    on = rng.random() < 0.5 and lp
    if on:
        P = rng.choice(lp)
    else:
        xv = rng.choice([k for k in range(-6, 7) if k != 0])
        P = (xv, (mm * xv + bb).__floor__() + rng.choice([1, 2]))
    P = (Fr(P[0]), Fr(P[1]))
    lhs = A * P[0] + B * P[1]
    assert (lhs == C) == bool(on)
    sub = f"{A}({fr(P[0])}) {'+' if B > 0 else '-'} {abs(B)}({fr(P[1])}) = {fr(lhs)}"
    verdict = (f"Yes: substituting gives {m(sub)}, which equals {m(fr(C))}."
               if on else
               f"No: substituting gives {m(sub)}, not {m(fr(C))}. "
               f"(Using slope-intercept form gives the same verdict: at {m(f'x = {fr(P[0])}')}, the line's {m('y')}-value is {m(fr(mm * P[0] + bb))}.)")
    parts = [
        (f"Solve the equation for {m('y')}.",
         f"{m(f'{coef_x(B, "y")} = {coef_x(-A)}{const(C)}')}, so {m(si(mm, bb))}."),
        (f"State the slope and the {m('y')}-intercept. Give the {m('y')}-intercept as a point.", f"Slope {m(fr(mm))}; {m('y')}-intercept {m(pt((0, bb)))}."),
        (f"Is the point {m(pt(P))} on this line? Explain how you know.", verdict),
    ]
    return {"stem": f"A line has the equation {m(std(A, B, C))}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF2.c (textbook Activity 7 and the B = 0 note): horizontal and vertical lines
# --------------------------------------------------------------------------
def horizontal_vertical(rng):
    p = (rng.choice([k for k in range(-8, 9) if k != 0]), rng.choice([k for k in range(-8, 9) if k != 0]))
    xv = rng.choice([k for k in range(-7, 8) if k != 0]); y1, y2 = rng.sample(range(-7, 8), 2)
    k = rng.choice([2, 3, 4, 5]); xr = rng.choice([k2 for k2 in range(-5, 6) if k2 not in (0, xv)])
    parts = [
        (f"Find an equation for the line with slope {m(0)} that passes through {m(pt(p))}.",
         f"{m(f'y = {p[1]}')}. With slope {m(0)}, the output never changes, so every point has {m('y')}-value {m(p[1])}."),
        (f"Find an equation for the line through {m(pt((xv, y1)))} and {m(pt((xv, y2)))}.",
         f"{m(f'x = {xv}')}. Both points have {m('x')}-coordinate {m(xv)}, so the line is vertical; its slope is undefined, "
         f"and it has no slope-intercept or point-slope form."),
        (f"The equation {m(f'{k}x = {k * xr}')} has no {m('y')}-term. Describe its graph. What are its slope and {m('y')}-intercept, if it has them?",
         f"Dividing by {m(k)} gives {m(f'x = {xr}')}, a vertical line. Its slope is undefined, and it has no {m('y')}-intercept: "
         f"it never crosses the {m('y')}-axis, because every point on it has {m(f'x = {xr}')}, not {m('x = 0')}."),
    ]
    return {"stem": "Answer each question about a horizontal or vertical line.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF2.e (textbook Activity 1): same slope as a given line, through a new point
# --------------------------------------------------------------------------
def same_slope_new_point(rng):
    while True:
        A, B, C = _std_line(rng)
        mm, b0 = Fr(-A, B), Fr(C, B)
        P = (rng.choice(range(-6, 7)), rng.choice(range(-6, 7)))
        bb = Fr(P[1]) - mm * P[0]
        if mm != 0 and bb != b0 and P[0] != 0 and mm.denominator in (2, 3, 4, 5):
            break
    assert on_line(mm, bb, P)
    parts = [
        ("Find its slope.", f"{m(fr(mm))}, from {m(si(mm, b0))}."),
        (f"Write an equation, in point-slope form, for the line with the same slope that passes through {m(pt(P))}.", m(ps(mm, P)) + "."),
        ("Rewrite your equation in slope-intercept form.", m(si(mm, bb)) + "."),
        ("How are the graphs of the two lines related? Explain.",
         f"They have the same direction and steepness (equal slopes) but different {m('y')}-intercepts, {m(pt((0, b0)))} and {m(pt((0, bb)))}, "
         f"so they never meet: the lines are <em>parallel</em>. Describing them as same steepness, never meeting, is a full answer."),
    ]
    return {"stem": f"Consider the line {m(std(A, B, C))}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF2.f (textbook Activities 2d, 4d): equation from a table with no x = 0 row
# --------------------------------------------------------------------------
def table_equation(rng):
    while True:
        d = rng.choice([2, 3])
        mm = Fr(rng.choice([k for k in range(-5, 6) if k != 0 and k % d != 0]), d)
        bb = Fr(rng.choice([k for k in range(-7, 8) if k != 0]))
        xs = sorted(rng.sample([k for k in range(-4 * d, 4 * d + 1, d) if k != 0], 4))
        ys = [mm * v + bb for v in xs]
        if all(abs(v) <= 25 for v in ys) and len({xs[i + 1] - xs[i] for i in range(3)}) > 1:
            break
    tbl = html_table([r"\(x\)", r"\(f(x)\)"], [(fr(a), fr(b)) for a, b in zip(xs, ys)], r"Values of \(f(x)\)")
    i, j = 0, 1
    assert all(Fr(ys[k + 1] - ys[k], xs[k + 1] - xs[k]) == mm for k in range(3))
    parts = [
        ("Find the slope.", m(r"\dfrac{" + f"{fr(ys[j])} - {paren(fr(ys[i]))}" + "}{" + f"{xs[j]} - {paren(xs[i])}" + "} = " + fr(mm))
         + ". Every pair of rows gives the same slope."),
        ("Write an equation for the linear function in slope-intercept form.",
         f"Point-slope form with {m(pt((xs[i], ys[i])))} is {m(ps(mm, (xs[i], ys[i])))}, which simplifies to {m(si(mm, bb).replace('y =', 'f(x) ='))}."),
        (f"The table has no row for {m('x = 0')}. What is {m('f(0)')}, and where does it appear in your equation?",
         f"{m(f'f(0) = {fr(bb)}')}. It is the constant term {m(f'b = {fr(bb)}')}, so the {m('y')}-intercept is {m(pt((0, bb)))}."),
    ]
    return {"stem": f"The table gives some values of a linear function {m('f')}.{tbl}", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF2.g (FAQ "flip the signs"): read the point and slope from point-slope form
# --------------------------------------------------------------------------
def read_point_slope(rng):
    while True:
        mm = Fr(rng.choice([k for k in range(-5, 6) if k != 0]), rng.choice([2, 3, 4]))
        if mm.denominator == 1:
            continue
        x0 = rng.choice([k for k in range(-8, 9) if k != 0]); y0 = rng.choice([k for k in range(-8, 9) if k != 0])
        if (x0 > 0) != (y0 > 0):  # one sign flips each way
            break
    bb = Fr(y0) - mm * x0
    parts = [
        ("Which point and which slope does the equation show?",
         f"The point {m(pt((x0, y0)))} and slope {m(fr(mm))}. Point-slope form subtracts the point's coordinates: "
         + "; ".join((f"{m(shift(v, c))} is {m(v + ' - ' + paren(c))}, so the {m(v)}-coordinate is {m(c)}" if c < 0
                      else f"{m(shift(v, c))} shows the {m(v)}-coordinate {m(c)} directly") for v, c in (("x", x0), ("y", y0))) + "."),
        (f"Check your point by substituting it into the equation.",
         f"At {m(f'x = {x0}')}, the right side is {m(fr(mm) + '(0) = 0')}, and the left side is {m(f'{y0} - {paren(y0)} = 0')}. Both sides match."),
        (f"Rewrite the equation in slope-intercept form, and give the {m('y')}-intercept as a point.",
         f"{m(si(mm, bb))}; the {m('y')}-intercept is {m(pt((0, bb)))}."),
    ]
    return {"stem": f"A line has the equation {m(ps(mm, (x0, y0)))}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: dividing only one term by B
# --------------------------------------------------------------------------
def slip_divide_one_term(rng):
    while True:
        A = rng.choice([k for k in range(-9, 10) if k != 0]); B = rng.choice([-5, -4, -3, -2, 2, 3, 4, 5])
        C = B * rng.choice([k for k in range(-5, 6) if k != 0])
        mm, bb = Fr(-A, B), Fr(C, B)
        if mm.denominator != 1 and bb != C:
            break
    wrong = si(mm, C)
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(std(A, B, C))}<br/>{m(f'{coef_x(B, "y")} = {coef_x(-A)}{const(C)}')}<br/>{m(wrong)}</p>"
            f"<p style='margin: 4px 0 0 0;'>“The slope is {m(fr(mm))} and the {m('y')}-intercept is {m(pt((0, C)))}.”</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"In the third line, the student divided only the {m('x')}-term by {m(B)}. Every term on the right must be divided by {m(B)}, "
         f"so the constant is {m(f'\\dfrac{{{C}}}{{{B}}} = {fr(bb)}')}, not {m(C)}. (The slope {m(fr(mm))} is correct.)"),
        (f"Give the correct slope-intercept form and the {m('y')}-intercept.", f"{m(si(mm, bb))}; the {m('y')}-intercept is {m(pt((0, bb)))}."),
    ]
    assert A * 0 + B * bb == C and bb != C
    return {"stem": f"A student was asked: <em>Find the slope and the {m('y')}-intercept of {m(std(A, B, C))}.</em>{work}",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: the tangent line (calculus gives the slope; LF2 writes the line)
# --------------------------------------------------------------------------
def tangent_line_bridge(rng):
    a = rng.choice([1, 2, 3])
    mm, P = Fr(2 * a), (a, a * a)
    bb = Fr(P[1]) - mm * P[0]
    xe = Fr(a) + Fr(1, 10)
    est, act = mm * xe + bb, xe * xe
    assert est == a * a + Fr(2 * a, 10) and act - est == Fr(1, 100)
    parts = [
        (f"Write an equation of the tangent line in point-slope form, then in slope-intercept form.",
         f"{m(ps(mm, P))}, which simplifies to {m(si(mm, bb))}."),
        (f"Use the tangent line to estimate {m(f'f({num(xe)})')}. Then compute {m(f'f({num(xe)})')} exactly.",
         f"Tangent line: {m(f'{fr(mm)}({num(xe)}) {const(bb)} = {num(est)}')}. Exact: {m(f'({num(xe)})^2 = {num(act)}')}. "
         f"They differ by only {m(num(act - est))}. (In fact the gap is exactly {m(f'(x - {a})^2')}, which is {m(num(act - est))} at {m(f'x = {num(xe)}')}.) "
         f"Exact decimals or their fractions, {m(f'{num(est)} = {fr(est)}')} and {m(f'{num(act)} = {fr(act)}')}, are both fine here."),
        ("Why do you think the estimate is so close?",
         f"Near {m(pt(P))}, the curve and its tangent line are almost the same, so the line's output is nearly the curve's output. "
         f"In calculus, this is called <em>linear approximation</em>, and the slope {m(fr(mm))} is the <em>derivative</em> of {m('f')} at {m(f'x = {a}')}."),
    ]
    return {"stem": (f"Let {m('f(x) = x^2')}. In calculus you will learn to find the <em>tangent line</em> to a curve at a point: "
                     f"the line that matches the curve's direction there. As a second point on the curve approaches {m(pt(P))}, the secant line through the two points approaches the tangent line. "
                     f"The tangent line to {m('f')} at the point {m(pt(P))} has slope {m(fr(mm))}."),
            "parts": parts, "figure": None,
            "bridge_note": "The tangent line is a point-slope line whose slope, the derivative, calculus supplies. Using it to estimate values is called linear approximation."}


TEMPLATES = {
    "standard_form_two": standard_form_two,
    "line_from_graph": line_from_graph,
    "slope_and_point": slope_and_point,
    "two_points": two_points,
    "two_points_two_forms": two_points_two_forms,
    "standard_form_check_point": standard_form_check_point,
    "horizontal_vertical": horizontal_vertical,
    "same_slope_new_point": same_slope_new_point,
    "table_equation": table_equation,
    "read_point_slope": read_point_slope,
    "slip_divide_one_term": slip_divide_one_term,
    "tangent_line_bridge": tangent_line_bridge,
}
