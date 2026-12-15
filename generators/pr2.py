"""PR2 Quadratic Models: templates. Item-type IDs refer to blueprints/ch1.md.

Heights are s(t) (h is never a function name). Whole-number inputs (units, tickets) use the whole
number nearest the vertex, confirmed by comparing neighbors; continuous inputs (time) keep the exact
vertex. Every answer carries units. All arithmetic is exact (Fraction) and asserted.
"""
from fractions import Fraction as Fr
import math

from common import m, num
from lf1 import fr, pt
from lf5 import money, big


def cents(v):
    """Money always with cents (for side-by-side comparisons)."""
    t = money(v)
    return t if "." in t else t + ".00"


def dec(v, places=None):
    """Exact decimal text (TeX-safe thousands); optional rounding."""
    v = Fr(v)
    if places is not None:
        q = Fr(round(v * 10 ** places), 10 ** places)
        return big(q)
    return big(v)


def poly(a, b, c, var="x"):
    """a var^2 + b var + c with decimal coefficients, no trailing zeros."""
    def co(v, first, power):
        v = Fr(v)
        if v == 0:
            return ""
        sign = "-" if v < 0 else ("" if first else "+")
        av = abs(v)
        body = ("" if (av == 1 and power) else dec(av)) + power
        return (sign + body) if first else f" {sign} {body}"
    s = co(a, True, f"{var}^2") + co(b, False, var) + co(c, False, "")
    return s


# --------------------------------------------------------------------------
# CheckIt: average age (minimum year, minimum age)
# --------------------------------------------------------------------------
def age_story(rng):
    while True:
        a = Fr(rng.choice(range(20, 51)), 10000); b = -Fr(rng.choice(range(20, 51)), 100); c = Fr(rng.choice(range(4000, 5000)), 100)
        xv = -b / (2 * a)
        k = c - b * b / (4 * a)
        if k >= 28 and xv - math.floor(xv) != Fr(1, 2):
            break
    year = 1900 + round(xv)
    town = rng.choice(["Nowheresville", "Madeupington", "Biggityberg"])
    parts = [
        ("In what year was the average age at a minimum? (Round to the nearest year.)",
         f"{m(r'x = -\dfrac{b}{2a} = -\dfrac{' + dec(b) + '}{2(' + dec(a) + ')} = ' + dec(xv, 2))}"
         f"{'' if Fr(round(xv * 100), 100) == xv else ' (rounded)'} years after 1900, so the year {m(year)}."),
        ("What was the minimum average age? (Round to the nearest tenth of a year.)",
         f"At the vertex, {m(f'a({dec(xv, 2)}) \\approx {dec(k, 1)}')}: the minimum average age was about {m(dec(k, 1))} years."),
    ]
    assert a * xv ** 2 + b * xv + c == k
    return {"stem": (f"Suppose that in the town of {town}, the average age of adult residents {m('x')} years after 1900 was "
                     f"{m(f'a(x) = {poly(a, b, c)}')} years."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# CheckIt: projectile s(t) = -16 t^2 + b t + c
# --------------------------------------------------------------------------
def projectile(rng, from_ground=False):
    r1 = rng.choice(range(5, 11)); r2 = 0 if from_ground else -rng.choice(range(1, r1 - 2))
    a = -16; b = a * (-r1 - r2); c = a * r1 * r2
    tm = Fr(-b, 2 * a); smax = a * tm ** 2 + b * tm + c
    parts = [
        ("How many seconds after launch does the projectile reach its maximum height?",
         f"{m(r't = -\dfrac{b}{2a} = -\dfrac{' + str(b) + '}{2(-16)} = ' + num(tm))} seconds."),
        ("What is the maximum height of the projectile?",
         f"{m(f's({num(tm)}) = {dec(smax)}')} feet."),
    ]
    start = "from the ground" if c == 0 else f"from an initial height of {m(c)} feet"
    assert smax == -16 * (tm - r1) * (tm - r2)
    return {"stem": f"A projectile is fired into the air {start}. Its height after {m('t')} seconds is {m(f's(t) = {poly(a, b, c, 't')}')} feet.",
            "parts": parts, "figure": None}


def projectile_height(rng):
    return projectile(rng, False)


def projectile_ground(rng):
    return projectile(rng, True)


# --------------------------------------------------------------------------
# CheckIt: production cost (whole units)
# --------------------------------------------------------------------------
def cost_story(rng):
    while True:
        a = Fr(rng.choice(range(1, 10)), 10); b = -rng.choice(range(100, 200)); c = rng.choice(range(10000, 30001))
        xv = -b / (2 * a)
        n = round(xv)
        cost = a * n * n + b * n + c
        if cost >= 100 and xv.denominator != 1 and xv - math.floor(xv) != Fr(1, 2):
            break
    lo, hi = math.floor(xv), math.ceil(xv)
    clo, chi = a * lo * lo + b * lo + c, a * hi * hi + b * hi + c
    assert min(clo, chi) == cost
    thing = rng.choice(["widgets", "whatsits", "thingamajigs"])
    parts = [
        (f"Which setting minimizes the daily cost?",
         f"The vertex is at {m(r'x = -\dfrac{' + str(b) + '}{2(' + dec(a) + ')} \\approx ' + dec(xv, 2))}. Settings are whole numbers, so compare "
         f"{m(f'C({lo}) = {cents(clo)}')} and {m(f'C({hi}) = {cents(chi)}')}: set the machine to {m(n)} {thing} per hour."),
        ("What is the minimum daily cost?", f"{m(cents(cost))} per day, at {m(n)} {thing} per hour."),
    ]
    return {"stem": (f"A machine can be set to make any whole number of {thing} per hour. Running it too slowly wastes labor; running it too fast wears it out. "
                     f"The daily cost, in dollars, of running it at {m('x')} {thing} per hour is {m(f'C(x) = {poly(a, b, c)}')}."), "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR2.a (Mid 12A, textbook Activity 1): full projectile analysis, factorable landing
# --------------------------------------------------------------------------
def projectile_full(rng):
    while True:
        r1 = rng.choice([3, 4, 5]); r2 = -Fr(rng.choice([1, 1, 3]), rng.choice([2, 4]))
        a = -16; b = a * (-r1 - r2); c = a * r1 * r2
        if b.denominator == 1 and c.denominator == 1 and c > 0:
            break
    s = lambda t: a * Fr(t) ** 2 + b * Fr(t) + c
    p, q = (-r2).numerator, (-r2).denominator
    fac = -16 // q
    import sympy as _sp
    _t = _sp.symbols("t")
    assert _sp.expand(fac * (q * _t + p) * (_t - r1) - (a * _t ** 2 + int(b) * _t + int(c))) == 0
    tm = -b / (2 * a); smax = s(tm)
    assert s(r1) == 0 and smax > 0
    parts = [
        (f"What does {m(f's(0) = {dec(c)}')} mean?", f"The ball is released {m(dec(c))} feet above the ground."),
        ("When does the ball reach its maximum height, and what is that height?",
         f"{m(r't = -\dfrac{' + dec(b) + '}{2(-16)} = ' + dec(tm))} seconds; {m(f's({dec(tm)}) = {dec(smax)}')} feet."),
        ("When does the ball hit the ground? (Factor.)",
         f"Set {m('s(t) = 0')}: {m(f'{fac}({q}t + {p})(t - {r1}) = 0')}, so {m(f't = -{fr(-r2)}')} or {m(f't = {r1}')}. "
         f"A negative time is before release, so the ball hits the ground {m(r1)} seconds after release."),
        ("What is a reasonable domain for the model? Explain.",
         f"{m(f'[0, {r1}]')}: from release until the ball hits the ground; after {m(r1)} seconds the formula gives negative heights, which don't describe the ball."),
    ]
    return {"stem": f"A ball is thrown upward from a rooftop. Its height above the ground, in feet, {m('t')} seconds after release is {m(f's(t) = {poly(a, b, c, 't')}')}.",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR2.b (Q2 1.5.2b, textbook Activity 3): revenue from a linear demand line
# --------------------------------------------------------------------------
def revenue_demand(rng):
    while True:
        slope = -rng.choice([1, 2, 3, 4]); p1 = rng.choice(range(4, 11)); q0 = rng.choice(range(40, 121, 2))
        p2 = p1 + rng.choice([1, 2, 3])
        q1, q2 = slope * p1 + q0, slope * p2 + q0
        pstar = Fr(q0, -2 * slope)
        if q2 > 0 and pstar.denominator in (1, 2) and pstar > p2:
            break
    qstar = slope * pstar + q0; rstar = pstar * qstar
    venue = rng.choice([("A climbing gym", "members", "monthly membership", "per month"), ("A food-delivery app", "subscribers", "monthly subscription", "per month"),
                        ("A community theater", "season-ticket holders", "season ticket", "per season")])
    who, people, item, per = venue
    sp_ = ("-" if slope == -1 else str(slope)) + "p"
    parts = [
        (f"Write a linear function {m('Q(p)')} for the number of {people}, in hundreds, at price {m('p')} dollars.",
         f"Slope {m(r'\dfrac{' + f'{q2} - {q1}' + '}{' + f'{p2} - {p1}' + '} = ' + str(slope))} hundred {people} per dollar; {m(f'{q1} = {slope}({p1}) + b')} gives {m(f'b = {q0}')}: "
         f"{m(f'Q(p) = {sp_} + {q0}')} hundred {people}."),
        (f"Revenue is price times quantity. Write the revenue {m('R(p)')}, in hundreds of dollars {per}.", m(f"R(p) = p({sp_} + {q0}) = {poly(slope, q0, 0, 'p')}") + f" hundred dollars {per}."),
        ("What price maximizes revenue?", f"{m(r'p = -\dfrac{' + str(q0) + '}{2(' + str(slope) + ')} = ' + num(pstar))}: {m(money(pstar))} per {item}."),
        (f"How many {people} pay at that price? What is the maximum revenue, in dollars?",
         f"{m(f'Q({num(pstar)}) = {num(qstar)}')} hundred, so {m(big(qstar * 100))} {people}; revenue {m(f'{num(pstar)} \\cdot {num(qstar)} = {num(rstar)}')} hundred dollars, or {m(money(rstar * 100))} {per}."),
    ]
    assert slope * pstar ** 2 + q0 * pstar == rstar
    return {"stem": (f"{who} has {m(big(q1 * 100))} {people} when the {item} costs {m(money(p1))}. Raising the price to {m(money(p2))} would leave "
                     f"{m(big(q2 * 100))} {people}. Assume the number of {people} is a linear function of the price."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR2.c (Mid 12B, textbook Activity 4): fence against a barn
# --------------------------------------------------------------------------
def barn_fence(rng):
    F = rng.choice(range(80, 401, 8))
    L = Fr(F, 4); W = Fr(F, 2); A = L * W
    assert A == L * (F - 2 * L) and A == Fr(F * F, 8)
    parts = [
        (f"Let {m('l')} be the length of each side perpendicular to the wall. Write the length {m('w')} of the side parallel to the wall in terms of {m('l')}.",
         f"The three fenced sides use {m(F)} feet: {m(f'2l + w = {F}')}, so {m(f'w = {F} - 2l')} feet."),
        (f"Write the area {m('A(l)')} and state a reasonable domain.", f"{m(f'A(l) = l({F} - 2l) = -2l^2 + {F}l')} square feet, with domain {m(f'(0, {num(Fr(F, 2))})')}: both {m('l')} and {m('w')} must be positive."),
        ("Find the dimensions that give the largest area, and the largest area.",
         f"{m(r'l = -\dfrac{' + str(F) + '}{2(-2)} = ' + num(L))} feet and {m(f'w = {F} - 2({num(L)}) = {num(W)}')} feet; "
         f"the area is {m(f'{num(L)} \\cdot {num(W)} = {big(A)}')} square feet."),
    ]
    return {"stem": (f"A rancher has {m(F)} feet of fencing for three sides of a rectangular pen. A long straight wall of the barn forms the fourth side. "
                     f"Use all {m(F)} feet of fencing."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR2.c extension: a garden split into two pens (no wall)
# --------------------------------------------------------------------------
def two_pens(rng):
    F = rng.choice(range(120, 601, 12))
    w = Fr(F, 6); L = Fr(F, 4); A = w * L
    assert 3 * w + 2 * L == F and A == Fr(F * F, 24)
    parts = [
        (f"Let {m('w')} be the length of each of the three parallel fences (the two ends and the divider), and {m('L')} the length of each long side. "
         f"Write an equation for the total fencing.", f"{m(f'3w + 2L = {F}')}, so {m(f'L = \\dfrac{{{F} - 3w}}{{2}}')}."),
        (f"Write the total area {m('A(w)')} as a function of {m('w')}.", m(f"A(w) = w \\cdot \\dfrac{{{F} - 3w}}{{2}} = -\\dfrac{{3}}{{2}}w^2 + {num(Fr(F, 2))}w") + " square feet."),
        ("Find the dimensions that give the largest total area, and that area.",
         f"{m(r'w = -\dfrac{' + num(Fr(F, 2)) + r'}{2\left(-\frac{3}{2}\right)} = ' + num(w))} feet and {m(f'L = {num(L)}')} feet; the area is "
         f"{m(f'{num(w)} \\cdot {num(L)} = {big(A)}')} square feet."),
    ]
    return {"stem": (f"A gardener has {m(F)} feet of fencing to enclose a rectangular garden and split it into two pens with one more fence across the middle, "
                     f"parallel to the two ends. Use all {m(F)} feet of fencing."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR2 (textbook Activity 2c): one height, two times, symmetry
# --------------------------------------------------------------------------
def two_times(rng):
    while True:
        T = rng.choice([4, 5, 6]); t1 = rng.choice(range(1, T)); t2 = T - t1
        if t1 < t2:
            break
    b = 16 * T  # s(t) = -16t^2 + 16T t = -16t(t - T)
    H = -16 * t1 * t1 + b * t1
    tm = Fr(T, 2); smax = -16 * tm ** 2 + b * tm
    assert -16 * t2 * t2 + b * t2 == H
    parts = [
        (f"When is the ball {m(H)} feet high?",
         f"Set {m(f'-16t^2 + {b}t = {H}')}. Then {m(f'16t^2 - {b}t + {H} = 0')}; divide by {m(16)}: {m(f't^2 - {T}t + {t1 * t2} = 0')}; factor: {m(f'(t - {t1})(t - {t2}) = 0')}. So the ball is there "
         f"at {m(t1)} {'second' if t1 == 1 else 'seconds'} after launch (going up) and {m(t2)} seconds after launch (coming down)."),
        ("When does the ball reach its maximum height? How is that time related to your two answers in part (a)?",
         f"At {m(f't = {num(tm)}')} seconds, exactly halfway between {m(t1)} and {m(t2)}: the parabola is symmetric about its vertex."),
        ("What is the maximum height?", f"{m(f's({num(tm)}) = {num(smax)}')} feet."),
    ]
    return {"stem": f"A ball is kicked straight up from the ground. Its height, in feet, after {m('t')} seconds is {m(f's(t) = -16t^2 + {b}t')}.",
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# PR2 (Check Your Understanding 3): whole-number input, compare neighbors
# --------------------------------------------------------------------------
def whole_tickets(rng):
    while True:
        a = -Fr(rng.choice(range(2, 9)), 10); b = Fr(rng.choice(range(250, 451, 5)), 10); c = -rng.choice(range(100, 501, 50))
        xv = -b / (2 * a)
        frac = xv - math.floor(xv)
        if xv.denominator != 1 and frac != Fr(1, 2) and Fr(1, 10) < frac < Fr(9, 10):
            break
    P = lambda x: a * Fr(x) ** 2 + b * Fr(x) + c
    lo, hi = math.floor(xv), math.ceil(xv)
    best = lo if P(lo) > P(hi) else hi
    assert P(best) == max(P(lo), P(hi)) and P(lo) != P(hi)
    parts = [
        ("Find the vertex of the profit model. Why can't its first coordinate be the answer?",
         f"{m(r'x = -\dfrac{' + dec(b) + '}{2(' + dec(a) + ')} \\approx ' + dec(xv, 2))}, and {m(f'P({dec(xv, 2)}) \\approx {dec(P(xv), 2)}')}: the vertex is about "
         f"{m(f'({dec(xv, 2)}, {dec(P(xv), 2)})')}, or {m(dec(xv, 2))} tickets and {m(cents(Fr(round(P(xv) * 100), 100)))}. The club can only sell a whole number of tickets."),
        ("Which whole numbers of tickets should you compare? Find the profit for each.",
         f"{m(lo)} and {m(hi)}: {m(f'P({lo}) = {cents(P(lo))}')} and {m(f'P({hi}) = {cents(P(hi))}')}."),
        ("How many tickets maximize profit, and what is the maximum profit?",
         f"{m(best)} tickets, for {m(cents(P(best)))}. The parabola opens downward, so every other whole number gives less."),
    ]
    return {"stem": (f"A club sells raffle tickets. Selling more tickets takes more advertising and bigger prizes, so costs grow faster than sales. "
                     f"The club's profit, in dollars, from selling {m('x')} tickets is modeled by {m(f'P(x) = {poly(a, b, c)}')}."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: reporting the time as the maximum height
# --------------------------------------------------------------------------
def slip_vertex_coordinate(rng):
    while True:
        b = rng.choice(range(48, 129, 8)); c = rng.choice(range(0, 41, 4))
        tm = Fr(b, 32)
        if tm.denominator in (1, 2, 4):
            break
    smax = -16 * tm ** 2 + b * tm + c
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec; color: #1a1a1a;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(r't = -\dfrac{' + str(b) + r'}{2(-16)} = ' + num(tm))}</p>"
            f"<p style='margin: 4px 0 0 0;'>“The maximum height is {m(num(tm))} feet.”</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"The computation is correct, but {m(num(tm))} is the <em>time</em> (in seconds) when the maximum happens, the first coordinate of the vertex. "
         f"The maximum height is the second coordinate: evaluate {m(f's({num(tm)})')}."),
        ("Give the correct maximum height, with units.", f"{m(f's({num(tm)}) = {dec(smax)}')} feet, {m(num(tm))} seconds after launch."),
    ]
    assert smax > 0
    return {"stem": (f"A ball's height, in feet, {m('t')} seconds after it is thrown is {m(f's(t) = {poly(-16, b, c, 't')}')}. "
                     f"A student was asked: <em>What is the maximum height of the ball?</em>{work}"),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: optimization beyond quadratics (open-top box)
# --------------------------------------------------------------------------
def box_bridge(rng):
    S = rng.choice([12, 18, 24])
    V = lambda x: Fr(x) * (S - 2 * Fr(x)) ** 2
    xs = [Fr(S, 12), Fr(S, 8), Fr(S, 6), Fr(5 * S, 24), Fr(S, 4)]
    vals = [V(v) for v in xs]
    best = Fr(S, 6)
    assert max(vals) == V(best) and all(V(best) >= V(Fr(k, 100)) for k in range(1, 100 * S // 2))
    from common import html_table
    tbl = html_table([r"\(x\) (inches)", r"\(V(x)\) (cubic inches)"], [(num(v), "") for v in xs], "Exercise 12 volume table: fill in V(x) for each cut size x")
    parts = [
        (f"Explain why the volume is {m(f'V(x) = x({S} - 2x)^2')}, and why {m(f'0 < x < {S // 2}')}.",
         f"Volume = base area × height. Cutting {m('x')} inches from both ends of each side leaves a square base {m(f'{S} - 2x')} inches on a side, and the folded sides make the height {m('x')}, so {m(f'V(x) = ({S} - 2x)^2 \\cdot x')}. "
         f"The side {m(f'{S} - 2x')} and the height {m('x')} must both be positive, so {m(f'0 < x < {S // 2}')}."),
        (f"Fill in the table for {m('x =')} " + ", ".join(m(num(v)) for v in xs) + ". Which cut appears to give the largest volume?",
         "; ".join(f"{m(f'V({num(v)}) = {num(V(v))}')}" for v in xs) + f". Among the {len(xs)} cut sizes in the table, {m(f'x = {num(best)}')} inches gives the largest volume, {m(num(V(best)))} cubic inches. (Part (c) explains why it is the overall maximum.)"),
        ("Why can't you use the vertex formula here? What do you think calculus adds?",
         f"{m('V')} is a cubic, not a quadratic, so it has no vertex formula, and a table only suggests where the maximum is. "
         f"Calculus finds where the slope of the tangent line, the derivative, is {m(0)}, and confirms that the largest volume is exactly at {m(f'x = {num(best)}')}."),
    ]
    return {"stem": (f"An open-top box is made from a {m(S)}-inch by {m(S)}-inch square of cardboard by cutting a square, {m('x')} inches on a side, "
                     f"from each corner and folding up the sides.{tbl}"),
            "parts": parts, "figure": None,
            "bridge_note": "Optimization beyond quadratics: calculus locates the maximum of any smooth model where the derivative is 0."}


TEMPLATES = {
    "age_story": age_story,
    "projectile_height": projectile_height,
    "projectile_ground": projectile_ground,
    "cost_story": cost_story,
    "projectile_full": projectile_full,
    "revenue_demand": revenue_demand,
    "barn_fence": barn_fence,
    "two_pens": two_pens,
    "two_times": two_times,
    "whole_tickets": whole_tickets,
    "slip_vertex_coordinate": slip_vertex_coordinate,
    "box_bridge": box_bridge,
}
