"""LF5 Linear Models and Meanings: templates. Item-type IDs refer to blueprints/ch1.md.

Answers carry units and a sentence of meaning. Money is shown in dollars and cents; large counts
use thousands separators ({,} in TeX). Every template computes with Fraction and asserts.
"""
from fractions import Fraction as Fr
import math

from common import m, num, html_table
from lf1 import fr

THINGS = [("book", 3, 15, 100, 1000), ("insulated cup", 4, 12, 100, 500), ("hat", 5, 13, 300, 600),
          ("poster", 1, 5, 50, 200), ("widget", 8, 20, 100, 1000)]


# --------------------------------------------------------------------------
# number formatting
# --------------------------------------------------------------------------
def big(v):
    """Exact number with TeX thousands separators: 48{,}000, 2{,}250.5."""
    v = Fr(v)
    s = num(v) if v.denominator != 1 else str(v.numerator)
    neg = s.startswith("-")
    s = s.lstrip("-")
    whole, _, dec = s.partition(".")
    whole = f"{int(whole):,}".replace(",", "{,}")
    return ("-" if neg else "") + whole + (("." + dec) if dec else "")


def money(v):
    """Dollar amount: \\$2{,}250 for whole dollars, \\$14.49 otherwise."""
    v = Fr(v)
    sign = "-" if v < 0 else ""
    v = abs(v)
    if v.denominator == 1:
        return f"{sign}\\${big(v)}"
    cents = v * 100
    assert cents.denominator == 1, "money must be whole cents"
    d, c = divmod(int(cents), 100)
    return f"{sign}\\${big(d)}.{c:02d}"


def d2(v):
    """Dollars without the sign: 12.10, 1{,}500, 0.75."""
    v = Fr(v)
    return big(v) if v.denominator == 1 else money(v).replace("\\$", "")


def lin(mm, bb, var="x", money_coef=False):
    """mx + b in CheckIt order, with decimals shown as decimals (two places for money)."""
    mm, bb = Fr(mm), Fr(bb)
    a = abs(mm)
    fmt = d2 if money_coef else (lambda v: num(v) if Fr(v).denominator != 1 else big(v))
    co = "" if a == 1 else fmt(a)
    first = ("-" if mm < 0 else "") + co + var
    if bb == 0:
        return first
    return first + (f" + {fmt(bb)}" if bb > 0 else f" - {fmt(-bb)}")


def an(n):
    """'an 8', 'a 7', 'an 11', 'an 18'."""
    s = str(n)
    return ("an " if s.startswith("8") or s in ("11", "18") or s.startswith("8") else "a ") + s


# --------------------------------------------------------------------------
# CheckIt scenario A: production cost
# --------------------------------------------------------------------------
def cost_story(rng):
    thing, lo, hi, blo, bhi = rng.choice(THINGS)
    mm = rng.choice(range(lo, hi + 1)); bb = rng.choice(range(blo, bhi + 1, 25 if bhi <= 500 else 100))
    x1, x2 = rng.sample(range(100, 1001, 10), 2)
    verb = rng.choice([("produce", "producing", "produced"), ("manufacture", "manufacturing", "manufactured")])
    y1, y2 = mm * x1 + bb, mm * x2 + bb
    assert Fr(y2 - bb, mm) == x2
    parts = [
        ("What is the slope? Explain what it represents in the context of the problem.",
         f"{m(mm)} dollars per {thing}: each additional {thing} adds {m(money(mm))} to the cost."),
        (f"What is the {m('y')}-intercept? Explain what it represents in the context of the problem.",
         f"{m(pt0(bb))}: the fixed costs, {m(money(bb))}, paid even when no {thing}s are {verb[2]}."),
        (f"Write a linear function to model the situation.", m(f"C(x) = {lin(mm, bb)}") + "."),
        (f"What is the cost of {verb[1]} {m(big(x1))} {thing}s?", f"{m(f'C({big(x1)}) = {mm}({big(x1)}) + {big(bb)} = {big(y1)}')}, so the cost is {m(money(y1))}."),
        (f"How many {thing}s can be {verb[2]} for {m(money(y2))}?",
         f"Solve {m(f'{lin(mm, bb)} = {big(y2)}')}: {m(f'{mm}x = {big(y2 - bb)}')}, so {m(f'x = {big(x2)}')} {thing}s."),
    ]
    return {"stem": (f"The cost of {verb[1]} {thing}s is {m(money(mm))} per {thing} plus an additional {m(money(bb))} for fixed costs. "
                     f"Let {m('C(x)')} be a linear function that models the cost of {verb[1]} {m('x')} {thing}s."),
            "parts": parts, "figure": None}


def pt0(b):
    return f"(0, {big(b)})"


# --------------------------------------------------------------------------
# CheckIt scenario B: town population with calendar years
# --------------------------------------------------------------------------
TOWNS = ["Sunnydale", "Capeside", "Hawkins", "Pawnee", "Hill Valley", "Springfield", "Stars Hollow", "Bayside"]


def population_story(rng, sign=-1):
    while True:
        bb = rng.choice(range(20000, 100001, 1000)); y0 = rng.choice(range(2018, 2025))
        rate = rng.choice(range(100, 2001, 50))
        if rate > bb * Fr(3, 100):  # at most 3% of the starting population per year
            continue
        mm = sign * rate
        xs = [k for k in range(3, 21) if y0 + k >= 2027]
        a, c = rng.sample(xs, 2)
        break
    town = rng.choice(TOWNS)
    pa, pc = mm * a + bb, mm * c + bb
    verb = "decreased" if sign < 0 else "increased"
    parts = [
        ("What is the slope? Explain what it represents in the context of the problem.",
         f"{m(big(mm))} people per year: the population {'drops' if mm < 0 else 'grows'} by {m(big(abs(mm)))} people each year."),
        (f"What is the {m('y')}-intercept? Explain what it represents in the context of the problem.",
         f"{m(pt0(bb))}: the population in {m(y0)}, when {m('x = 0')}."),
        ("Write a linear function to model the situation.", m(f"P(x) = {lin(mm, bb)}") + "."),
        (f"According to the model, what will the population be in {m(y0 + a)}?",
         f"{m(y0 + a)} is {m(a)} years after {m(y0)}, so {m(f'P({a}) = {big(mm)}({a}) + {big(bb)} = {big(pa)}')} people."),
        (f"According to the model, in what year will the population be {m(big(pc))}?",
         f"Solve {m(f'{lin(mm, bb)} = {big(pc)}')}: {m(f'{big(mm)}x = {big(pc - bb)}')}, so {m(f'x = {c}')} years after {m(y0)}, "
         f"which is the year {m(y0 + c)}."),
    ]
    assert Fr(pc - bb, mm) == c
    return {"stem": (f"The recent change in the population of {town} can be described linearly. In {m(y0)}, the population was "
                     f"{m(big(bb))}, and it has {verb} by {m(big(abs(mm)))} people per year since. Let {m('P(x)')} be a linear function that "
                     f"models the population {m('x')} years after {m(y0)}."),
            "parts": parts, "figure": None}


def shrinking_town(rng):
    return population_story(rng, -1)


# --------------------------------------------------------------------------
# CheckIt scenario E: leaky tank (negative slope)
# --------------------------------------------------------------------------
def leaky_tank(rng):
    vessel = rng.choice(["bucket", "tank"]); unit = rng.choice(["minute", "hour"])
    bb = rng.choice(range(50, 201, 5)); r = rng.choice(range(2, 8))
    xs = list(range(1, bb // r))
    a, c = rng.sample(xs, 2)
    wa, wc = bb - r * a, bb - r * c
    parts = [
        ("What is the slope? Explain what it represents in the context of the problem.",
         f"{m(-r)} ounces per {unit}: the {vessel} loses {m(r)} ounces of water each {unit}. "
         f"(The slope is negative because the amount is decreasing; describing it as a loss of {m(r)} ounces per {unit} says the same thing.)"),
        (f"What is the {m('y')}-intercept? Explain what it represents in the context of the problem.",
         f"{m(pt0(bb))}: the {vessel} held {m(bb)} ounces at the start, before any water leaked."),
        ("Write a linear function to model the situation.", m(f"W(x) = {lin(-r, bb)}") + "."),
        (f"How much water is left after {m(a)} {unit}s?", f"{m(f'W({a}) = -{r}({a}) + {bb} = {wa}')} ounces."),
        (f"After how many {unit}s will {m(wc)} ounces be left?",
         f"Solve {m(f'{lin(-r, bb)} = {wc}')}: {m(f'-{r}x = {wc - bb}')}, so {m(f'x = {c}')} {unit}s."),
    ]
    assert bb - r * c == wc
    return {"stem": (f"A leaky {vessel} is losing water at a constant rate of {m(r)} ounces per {unit}. The {vessel} originally contained "
                     f"{m(bb)} ounces of water. Let {m('W(x)')} be the amount of water left in the {vessel} after {m('x')} {unit}s."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# CheckIt scenario C: phone plan (x counts ADDITIONAL lines)
# --------------------------------------------------------------------------
def phone_plan(rng):
    bb = rng.choice(range(20, 41)); mm = rng.choice([5, 10, 15])
    a, c = rng.sample(range(1, 6), 2)
    ya, yc = mm * a + bb, mm * c + bb
    parts = [
        ("Write a linear function to model the situation.", m(f"C(x) = {lin(mm, bb)}") + "."),
        (f"What is the {m('y')}-intercept? Explain what it represents in the context of the problem.",
         f"{m(pt0(bb))}: with no additional lines, the plan costs {m(money(bb))} a month, the price of the first line alone."),
        (f"What is the monthly cost for a family with {m(a + 1)} lines in total?",
         f"{m(a + 1)} lines is {m(a)} additional line{'s' if a != 1 else ''}, so {m(f'C({a}) = {mm}({a}) + {bb} = {ya}')}: {m(money(ya))} a month."),
        (f"A family's monthly bill is {m(money(yc))}. How many lines do they have in total?",
         f"Solve {m(f'{lin(mm, bb)} = {yc}')}: {m(f'x = {c}')} additional line{'s' if c != 1 else ''}, so {m(c + 1)} lines in total."),
    ]
    assert Fr(yc - bb, mm) == c
    return {"stem": (f"The monthly cost for a cell phone plan is {m(money(bb))} for the first line and an additional {m(money(mm))} "
                     f"for each additional line on the plan. Let {m('C(x)')} be the monthly cost for {m('x')} additional lines."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF5.e (Mid 10A, textbook Activity 5): build a model from two data points
# --------------------------------------------------------------------------
def rideshare_two_points(rng):
    base = Fr(rng.choice(range(250, 501, 25)), 100); rate = Fr(rng.choice(range(110, 221, 5)), 100)
    dd1, dd2 = sorted(rng.sample(range(3, 19), 2)); d3 = rng.choice([k for k in range(4, 26) if k not in (dd1, dd2)])
    f1, f2, f3 = base + rate * dd1, base + rate * dd2, base + rate * d3
    assert (f2 - f1) / (dd2 - dd1) == rate and f1 - rate * dd1 == base
    parts = [
        ("Find the slope. Include units, and explain what it means.",
         f"{m(r'\dfrac{' + f'{d2(f2)} - {d2(f1)}' + '}{' + f'{dd2} - {dd1}' + '} = ' + d2(rate))} dollars per mile: each additional mile adds {m(money(rate))} to the fare."),
        (f"Write a linear model {m('F(d)')} for the fare, in dollars, for a ride of {m('d')} miles.",
         f"{m(f'{d2(f1)} = {d2(rate)}({dd1}) + b')} gives {m(f'b = {d2(base)}')}, so {m(f'F(d) = {lin(rate, base, 'd', True)}')}."),
        (f"What is the {m('y')}-intercept of your model, and what does it represent?",
         f"{m(f'(0, {d2(base)})')}: a fixed charge of {m(money(base))} that every ride pays before any miles, such as a base fare or booking fee."),
        (f"What would a ride of {m(d3)} miles cost?", f"{m(f'F({d3}) = {d2(rate)}({d3}) + {d2(base)} = {d2(f3)}')}, so {m(money(f3))}."),
    ]
    return {"stem": (f"A rideshare company charges a fixed amount plus a constant amount per mile. A ride of {m(dd1)} miles costs {m(money(f1))}, "
                     f"and a ride of {m(dd2)} miles costs {m(money(f2))}."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF5 extension (textbook Activity 6): compare two plans
# --------------------------------------------------------------------------
def compare_plans(rng):
    while True:
        fee = rng.choice(range(40, 151, 10)); a = Fr(rng.choice(range(500, 1201, 50)), 100)
        b = a + Fr(rng.choice(range(50, 301, 25)), 100)
        xs = fee / (b - a)
        if xs.denominator == 1 and 10 <= xs <= 80:
            break
    xs = int(xs)
    shop = rng.choice([("Print Pros", "Quick Tees", "shirt", "shirts"), ("Sign Shop", "Banner Barn", "yard sign", "yard signs"),
                       ("Mug Masters", "Cup Craft", "printed mug", "printed mugs")])
    A, B, unit, units = shop
    cost = a * xs + fee
    assert cost == b * xs
    parts = [
        (f"Write a function {m('A(x)')} for the cost, in dollars, of {m('x')} {units} at {A}.", m(f"A(x) = {lin(a, fee, 'x', True)}") + "."),
        (f"Write a function {m('B(x)')} for the cost of {m('x')} {units} at {B}.", m(f"B(x) = {lin(b, 0, 'x', True)}") + "."),
        (f"For what number of {units} do the two businesses charge the same amount? What is that cost?",
         f"Solve {m(f'{lin(a, fee, 'x', True)} = {lin(b, 0, 'x', True)}')}: {m(f'{big(fee)} = {d2(b - a)}x')}, so {m(f'x = {xs}')} {units}. Both charge {m(money(cost))}."),
        (f"For which positive whole numbers of {units} is each business cheaper? Explain.",
         f"{B} is cheaper for {m(1)} to {m(xs - 1)} {units}; at {m(xs)} they cost the same; {A} is cheaper for {m(xs + 1)} or more. "
         f"Each {unit} at {A} is {m(money(b - a))} cheaper. At {m(xs)} {units}, those savings exactly offset the {m(money(fee))} setup fee; "
         f"starting at {m(xs + 1)} {units}, the savings exceed it."),
    ]
    return {"stem": (f"{A} charges a {m(money(fee))} setup fee plus {m(money(a))} per {unit}. {B} has no setup fee and charges {m(money(b))} per {unit}."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF5.a/b with domain: interpret a given decreasing model (Check Your Understanding 2)
# --------------------------------------------------------------------------
def candle_model(rng):
    while True:
        h0 = rng.choice(range(6, 16)); r = Fr(rng.choice([25, 50, 75, 125, 150]), 100)
        T = h0 / r
        if T.denominator == 1:
            break
    T = int(T)
    parts = [
        ("What is the slope? Explain what it represents, with units.",
         f"{m(num(-r))} inches per hour: the candle gets {m(num(r))} inch shorter every hour it burns."),
        (f"What is the vertical intercept (the value at {m('t = 0')})? Explain what it represents.", f"{m(f'(0, {h0})')}: the candle is {m(h0)} inches tall when it is lit."),
        (f"Find the {m('t')}-intercept, and explain what it represents.",
         f"Solve {m(f'{h0} - {num(r)}t = 0')}: {m(f't = {T}')}. The candle burns down completely after {m(T)} hours."),
        (f"What is a reasonable domain for the model? Explain.",
         f"{m(f'[0, {T}]')}, that is, {m(f'0 \\le t \\le {T}')}: the model starts when the candle is lit and includes {m(f't = {T}')}, when the height reaches {m(0)}. "
         f"Beyond {m(T)} hours the formula would predict a negative height."),
    ]
    assert h0 - r * T == 0
    return {"stem": f"A candle's height, in inches, {m('t')} hours after it is lit is {m(f'H(t) = {h0} - {num(r)}t')}.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF5.c/d from a table: savings account
# --------------------------------------------------------------------------
def savings_table(rng):
    s0 = rng.choice(range(150, 601, 25)); r = rng.choice(range(40, 131, 5))
    ms = sorted(rng.sample(range(1, 11), 3))
    rows = [(0, s0)] + [(k, s0 + r * k) for k in ms]
    goal = s0 + r * rng.choice(range(14, 25)) + rng.choice(range(5, r - 4, 5))
    need = math.ceil(Fr(goal - s0, r))
    assert s0 + r * need >= goal > s0 + r * (need - 1)
    pred = rng.choice(range(12, 19))
    tbl = html_table(["Months since opening", "Balance (dollars)"], [(a, f"{b:,}") for a, b in rows], "Savings account balance")
    parts = [
        ("Find the rate of change, and explain what it means.",
         f"{m(r'\dfrac{' + f'{big(rows[2][1])} - {big(rows[1][1])}' + '}{' + f'{rows[2][0]} - {rows[1][0]}' + '} = ' + str(r))} dollars per month (every pair of rows gives {m(r)}): Andrés adds {m(money(r))} each month."),
        (f"Write a linear model {m('B(t)')} for the balance after {m('t')} months.", m(f"B(t) = {lin(r, s0, 't')}") + "."),
        (f"Predict the balance after {m(pred)} months.", f"{m(f'B({pred}) = {r}({pred}) + {s0} = {big(r * pred + s0)}')}, so {m(money(r * pred + s0))}."),
        (f"Andrés's goal is {m(money(goal))}. After how many whole months will his balance first be at least {m(money(goal))}?",
         f"Solve {m(f'{lin(r, s0, 't')} = {big(goal)}')}: "
         f"{m(f't = {num(Fr(goal - s0, r))}') if Fr(goal - s0, r).denominator == 1 else m(f't \\approx {num(round(Fr(goal - s0, r), 2))}')}. He deposits once a month, so round <em>up</em>: after {m(need)} months "
         f"the balance is {m(money(s0 + r * need))}, while after {m(need - 1)} months it is only {m(money(s0 + r * (need - 1)))}."),
    ]
    return {"stem": f"Andrés opens a savings account and deposits the same amount each month; the account earns no interest. The table shows his balance.{tbl}", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Rounding in context: round down for a budget
# --------------------------------------------------------------------------
def budget_rounding(rng):
    while True:
        fee = Fr(rng.choice(range(500, 1501, 25)), 100); price = Fr(rng.choice(range(1800, 4501, 25)), 100)
        budget = rng.choice(range(150, 401, 10))
        n = (budget - fee) / price
        if n.denominator != 1 and n - math.floor(n) > Fr(1, 2):
            break
    k = math.floor(n)
    assert fee + price * k <= budget < fee + price * (k + 1)
    parts = [
        (f"Write a model {m('C(x)')} for the cost of an order of {m('x')} tickets.", m(f"C(x) = {lin(price, fee, 'x', True)}") + "."),
        (f"Temporarily allow {m('x')} to be any nonnegative real number. Solve {m(f'C(x) = {budget}')}, and round to two decimal places.",
         f"{m(f'{d2(price)}x = {d2(budget - fee)}')}, so {m(f'x \\approx {num(round(float(n), 2))}')}."),
        (f"What is the greatest number of tickets the group can buy with {m(money(budget))}? Explain why rounding to the nearest whole number would be wrong here.",
         f"{m(k)} tickets. {m(f'C({k}) = {money(fee + price * k)}')} fits the budget, but {m(f'C({k + 1}) = {money(fee + price * (k + 1))}')} does not. "
         f"Rounding {m(num(round(float(n), 2)))} to the nearest whole number gives {m(k + 1)}, which costs more than they have, so round <em>down</em>."),
    ]
    return {"stem": (f"A ticket website charges a {m(money(fee))} processing fee per order plus {m(money(price))} per ticket. "
                     f"A student group has {m(money(budget))} to spend."),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# LF5.c/d: evaluate vs solve (function notation in context)
# --------------------------------------------------------------------------
def evaluate_vs_solve(rng):
    fee = rng.choice(range(60, 151, 5)); r = rng.choice(range(40, 131, 5))
    a, c = rng.sample(range(2, 9), 2)
    ya, yc = r * a + fee, r * c + fee
    parts = [
        (f"Find {m(f'M({a})')}, and explain what it means.",
         f"{m(f'M({a}) = {r}({a}) + {fee} = {big(ya)}')}: a move of {m(a)} hours costs {m(money(ya))}."),
        (f"Solve {m(f'M(h) = {yc}')}, and explain what your answer means.",
         f"{m(f'{r}h + {fee} = {yc}')}, so {m(f'{r}h = {yc - fee}')} and {m(f'h = {c}')}: a move that costs {m(money(yc))} lasted {m(c)} hours."),
        (f"In one sentence, explain the difference between parts (a) and (b).",
         f"In (a) the input (hours) is known and we <em>evaluate</em> to find the output (cost); in (b) the output (cost) is known and we "
         f"<em>solve</em> for the input (hours)."),
    ]
    assert Fr(yc - fee, r) == c
    return {"stem": f"A moving company charges {m(f'M(h) = {r}h + {fee}')} dollars for a move that takes {m('h')} hours.", "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Spot the Slip: solving for x but reporting it as the year
# --------------------------------------------------------------------------
def slip_year(rng):
    y0 = rng.choice(range(2018, 2025)); bb = rng.choice(range(30000, 80001, 1000)); mm = rng.choice(range(300, 1501, 100))
    c = rng.choice([k for k in range(4, 15) if y0 + k >= 2028]); target = bb + mm * c
    town = rng.choice(["Riverside", "Mesa Verde", "Cedar Falls", "Lake Marin"])
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec; color: #1a1a1a;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>{m(f'{lin(mm, bb)} = {big(target)}')}<br/>{m(f'{big(mm)}x = {big(target - bb)}')}<br/>{m(f'x = {c}')}</p>"
            f"<p style='margin: 4px 0 0 0;'>“The population will be {m(big(target))} in year {m(c)}.”</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"The algebra is correct, but {m(f'x = {c}')} counts years <em>after</em> {m(y0)}, not the calendar year. "
         f"The student forgot to add {m(y0)}."),
        ("Give the correct answer.", f"{m(f'{y0} + {c} = {y0 + c}')}: the population reaches {m(big(target))} in {m(y0 + c)}."),
    ]
    assert bb + mm * c == target
    return {"stem": (f"The population of {town} is modeled by {m(f'P(x) = {lin(mm, bb)}')}, where {m('x')} is the number of years after {m(y0)}. "
                     f"A student was asked: <em>In what year will the population be {m(big(target))}?</em>{work}"),
            "parts": parts, "figure": None}


# --------------------------------------------------------------------------
# Bridge: marginal cost (the derivative of cost)
# --------------------------------------------------------------------------
def marginal_cost_bridge(rng):
    fixed = rng.choice([1500, 2000, 2500]); r = Fr(rng.choice([25, 30, 40]), 100)
    a = Fr(1, 2); k = Fr(1, 10000)
    def L(x): return fixed + r * x
    def N(x): return fixed + 1000 + a * x - k * x * x
    d = {x0: (L(x0 + 1) - L(x0), N(x0 + 1) - N(x0)) for x0 in (1000, 2000)}
    assert d[1000][0] == d[2000][0] == r
    assert d[1000][1] == a - k * 2001 and d[2000][1] == a - k * 4001 and d[2000][1] > 0
    parts = [
        (f"Using Daisy's linear model {m(f'C(x) = {lin(r, fixed, 'x', True)}')}, find the cost of making the 1,001st doughnut, {m('C(1001) - C(1000)')}, "
         f"and of making the 2,001st, {m('C(2001) - C(2000)')}.",
         f"Both are {m(money(r))}, the slope: for a linear model, one more doughnut always adds the same amount."),
        (f"A larger bakery gets bulk discounts on ingredients. Its monthly cost is {m(f'K(x) = {big(fixed + 1000)} + 0.5x - 0.0001x^2')} dollars for {m(r'0 \le x \le 2{,}400')} doughnuts. Find {m('K(1001) - K(1000)')} and {m('K(2001) - K(2000)')}.",
         f"{m('K(1001) - K(1000) = ' + num(d[1000][1]))} and {m('K(2001) - K(2000) = ' + num(d[2000][1]))} dollars: about "
         f"{m(money(round(d[1000][1], 2)))} and {m(money(round(d[2000][1], 2)))}. At the larger bakery, each extra doughnut costs less as production grows."),
        ("Why is the cost of one more doughnut the same every time for Daisy's shop but not for the larger bakery?",
         f"A line has the same slope everywhere, so the cost of one more is always {m(money(r))}. The graph of {m('K')} curves, so its steepness changes. "
         f"Economists call the cost of one more item the <em>marginal cost</em>. Calculus approximates it with the slope of the tangent line, "
         f"the <em>derivative</em> {m("K'(x)")}: here {m("K'(1000) = " + num(a - 2 * k * 1000))}, very close to the one-more cost of {m(chr(92) + '$' + num(d[1000][1]))}, and {m("K'")} shrinks as {m('x')} grows."),
    ]
    return {"stem": f"Daisy's Doughnut Shop pays {m(money(fixed))} in fixed monthly costs plus {m(money(r))} per doughnut.", "parts": parts, "figure": None,
            "bridge_note": "Marginal cost: for a linear cost model it is the slope; for a curved model calculus finds it as the derivative."}


TEMPLATES = {
    "cost_story": cost_story,
    "shrinking_town": shrinking_town,
    "leaky_tank": leaky_tank,
    "phone_plan": phone_plan,
    "rideshare_two_points": rideshare_two_points,
    "compare_plans": compare_plans,
    "candle_model": candle_model,
    "savings_table": savings_table,
    "budget_rounding": budget_rounding,
    "evaluate_vs_solve": evaluate_vs_solve,
    "slip_year": slip_year,
    "marginal_cost_bridge": marginal_cost_bridge,
}
