"""FN3 Characteristics of a Function's Graph: templates. Item types: blueprints/ch1.md.

Graphs are polylines through integer vertices. Every feature is computed exactly
(Fractions) by `features()`, which encodes CONVENTIONS.md:
  - local extrema are strict, interior, and only where the direction changes
    (corners and flat stretches are not extrema; endpoints are never local)
  - a filled end can be the global max/min; an open end never is (ties go to an
    included point); arrow ends extend without bound
  - increasing/decreasing/constant: open x-intervals joined with a union
"""
from fractions import Fraction as Fr

import sympy as sp

from common import x, m, num, plot_features

INF = float("inf")


# --------------------------------------------------------------------------
# Feature engine
# --------------------------------------------------------------------------
def _slope(p, q):
    return Fr(q[1] - p[1], q[0] - p[0])


def features(pts, ends):
    """pts: [(x, y)] with increasing x; ends: (left, right) in closed/open/ray."""
    pts = [(Fr(a), Fr(b)) for a, b in pts]
    n = len(pts)
    slopes = [_slope(pts[i], pts[i + 1]) for i in range(n - 1)]
    L, R = ends
    # ---- domain
    lo = -INF if L == "ray" else pts[0][0]
    hi = INF if R == "ray" else pts[-1][0]
    # ---- which heights are attained (included points) and sup / inf
    included = list(pts[1:-1])
    if L == "closed":
        included.append(pts[0])
    if R == "closed":
        included.append(pts[-1])
    all_y = [p[1] for p in pts]
    sup, inf_ = max(all_y), min(all_y)
    if L == "ray" and slopes[0] < 0: sup = INF
    if L == "ray" and slopes[0] > 0: inf_ = -INF
    if R == "ray" and slopes[-1] > 0: sup = INF
    if R == "ray" and slopes[-1] < 0: inf_ = -INF
    inc_y = [p[1] for p in included]
    # a ray's flat continuation also attains its height
    gmax = sup if sup != INF and sup in inc_y else None
    gmin = inf_ if inf_ != -INF and inf_ in inc_y else None
    # ---- local extrema: strict sign change at an interior vertex
    lmax, lmin = [], []
    for i in range(1, n - 1):
        sl, sr = slopes[i - 1], slopes[i]
        if sl > 0 and sr < 0:
            lmax.append(pts[i])
        if sl < 0 and sr > 0:
            lmin.append(pts[i])
    # ---- monotone runs over x
    xs_b = [lo] + [p[0] for p in pts[1:-1]] + [hi]   # boundaries of each segment (rays extend)
    runs = {"inc": [], "dec": [], "con": []}
    for i, s in enumerate(slopes):
        k = "inc" if s > 0 else "dec" if s < 0 else "con"
        a, b = xs_b[i], xs_b[i + 1]
        if runs[k] and runs[k][-1][1] == a:
            runs[k][-1] = (runs[k][-1][0], b)
        else:
            runs[k].append((a, b))
    # ---- intercepts
    def y_at(t):
        if t < pts[0][0]:
            return pts[0][1] + slopes[0] * (t - pts[0][0])
        if t > pts[-1][0]:
            return pts[-1][1] + slopes[-1] * (t - pts[-1][0])
        for i in range(n - 1):
            if pts[i][0] <= t <= pts[i + 1][0]:
                return pts[i][1] + slopes[i] * (t - pts[i][0])

    def on_graph(t):
        if t < lo or t > hi: return False
        if t == pts[0][0] and L == "open": return False
        if t == pts[-1][0] and R == "open": return False
        return True

    xints = set()
    segs = list(range(n - 1))
    for i in segs:
        (ax_, ay_), (bx_, by_) = pts[i], pts[i + 1]
        if ay_ == 0 and by_ == 0:
            raise ValueError("flat segment on the x-axis")
        if min(ay_, by_) <= 0 <= max(ay_, by_):
            xints.add(ax_ - ay_ / slopes[i])
    for side, s, (px, py) in (("L", slopes[0], pts[0]), ("R", slopes[-1], pts[-1])):
        ray = (L if side == "L" else R) == "ray"
        if ray and s != 0:
            t = px - py / s
            if (side == "L" and t < px) or (side == "R" and t > px):
                xints.add(t)
    xints = sorted(t for t in xints if on_graph(t))
    yint = y_at(Fr(0)) if on_graph(Fr(0)) else None
    # range interval
    def br(v, attained, left):
        if v in (INF, -INF):
            return "(" if left else ")"
        return ("[" if left else "]") if attained else ("(" if left else ")")
    rng = (inf_, sup, gmin is not None or inf_ == -INF and False, gmax is not None)
    return {"pts": pts, "ends": ends, "slopes": slopes, "domain": (lo, hi, L == "closed", R == "closed"),
            "range": (inf_, sup, inf_ in inc_y, sup in inc_y), "gmax": gmax, "gmin": gmin,
            "lmax": lmax, "lmin": lmin, "inc": runs["inc"], "dec": runs["dec"], "con": runs["con"],
            "xints": xints, "yint": yint, "y_at": y_at}


def _b(v):
    if v == INF: return r"\infty"
    if v == -INF: return r"-\infty"
    return num(v)


def interval_tex(lo, hi, lclosed, rclosed):
    l = "[" if (lclosed and lo != -INF) else "("
    r = "]" if (rclosed and hi != INF) else ")"
    return f"{l}{_b(lo)}, {_b(hi)}{r}"


def union_tex(runs):
    return r" \cup ".join(f"({_b(a)}, {_b(b)})" for a, b in runs) if runs else None


def pt(p):
    return f"({num(p[0])}, {num(p[1])})"


def _dir(slope, side):
    """Direction an end arrow points: right arrow follows the slope, left arrow reverses it."""
    if side == "right":
        return "up and to the right" if slope > 0 else "down and to the right" if slope < 0 else "to the right"
    return "down and to the left" if slope > 0 else "up and to the left" if slope < 0 else "to the left"


def _tip(p, q):
    """Arrowhead position used by plot_features (1.6 units of x beyond the end), to the nearest 0.5."""
    ext = Fr(8, 5)
    dx = 1 if q[0] > p[0] else -1
    s = _slope(p, q)
    tx, ty = q[0] + dx * ext, q[1] + s * dx * ext
    r = lambda v: num(Fr(round(2 * v), 2))
    return f"({r(tx)}, {r(ty)})"


def describe(F):
    """Neutral alt text: trace the vertices left to right; never names a feature."""
    pts, (L, R), sl = F["pts"], F["ends"], F["slopes"]
    if L == "ray":
        start = (f"Starting at an arrowhead near {_tip(pts[1], pts[0])} pointing {_dir(sl[0], 'left')}, "
                 f"the graph goes in straight segments through {pt(pts[0])}")
    else:
        start = f"Starting at {'a filled' if L == 'closed' else 'an open'} dot at {pt(pts[0])}, the graph goes in straight segments"
    mid = ", ".join(pt(p) for p in pts[1:-1])
    if R == "ray":
        end = f"then {pt(pts[-1])}, and continues to an arrowhead near {_tip(pts[-2], pts[-1])} pointing {_dir(sl[-1], 'right')}"
    else:
        end = f"ending at {'a filled' if R == 'closed' else 'an open'} dot at {pt(pts[-1])}"
    return f"{start} to {mid}, {end}."


def value_table(F):
    """Half-unit table of values over the plotted x-range (FN2 style); open ends marked."""
    pts, (L, R) = F["pts"], F["ends"]
    rows = []
    t = pts[0][0]
    while t <= pts[-1][0]:
        v = num(F["y_at"](t))
        if t == pts[0][0] and L == "open" or t == pts[-1][0] and R == "open":
            v = f"undefined (open dot at ({num(t)}, {v}))"
        rows.append((num(t), v))
        t += Fr(1, 2)
    return rows


def _fig(F, fname, name, table=True):
    f = plot_features([(float(a), float(b)) for a, b in F["pts"]], F["ends"], fname, name)
    xmin, xmax, ymin, ymax = f["window"]
    rays = ""
    f["alt"] = (f"Graph of {name}. {describe(F)} {rays} Grid lines are 1 unit apart; the x-axis is shown from {xmin} to {xmax} "
                f"and the y-axis from {ymin} to {ymax}." + (" A table of values for this graph is available below it." if table else "")).replace("  ", " ")
    f["name"] = name
    if not table:
        return f
    f["table"] = value_table(F)
    f["table_headers"] = [r"\(x\)", f"\\({name}(x)\\)"]
    f["table_caption"] = f"Selected values of \\({name}(x)\\) on the graph, every 0.5 unit"
    f["table_toggle"] = "Table of values for the graph"
    return f


# --------------------------------------------------------------------------
# Random graph shapes
# --------------------------------------------------------------------------
STEPS = [(1, 1), (1, 2), (2, 1), (1, 3), (2, 2), (2, 3), (1, -1), (1, -2), (2, -1), (1, -3), (2, -2), (2, -3), (2, 4), (2, -4)]


def _walk(rng, pattern, x0, y0):
    """pattern: list of 'u'/'d'/'f' (up/down/flat) per segment."""
    pts = [(x0, y0)]
    for d in pattern:
        if d == "f":
            run, rise = rng.choice([2, 3]), 0
        else:
            run, rise = rng.choice([(r, abs(s)) for r, s in STEPS])
            rise = rise if d == "u" else -rise
        pts.append((pts[-1][0] + run, pts[-1][1] + rise))
    return pts


def _good(F, need_xints=1, max_abs=9):
    ys = [p[1] for p in F["pts"]]
    xs = [p[0] for p in F["pts"]]
    if max(abs(v) for v in ys) > max_abs or max(abs(v) for v in xs) > 10:
        return False
    if len(F["xints"]) < need_xints or F["yint"] is None:
        return False
    lo, hi = F["domain"][0], F["domain"][1]
    if not (lo < 0 < hi) or 0 in [p[0] for p in (F["pts"][0], F["pts"][-1])]:
        return False   # y-intercept strictly inside the domain, as in CheckIt
    if any((2 * t).denominator != 1 for t in F["xints"]) or (2 * F["yint"]).denominator != 1:
        return False
    # keep intercepts away from vertices that would be ambiguous corners on the axis
    return True


def _make(rng, pattern, ends, need_xints=1, extra=lambda F: True):
    for _ in range(4000):
        x0 = rng.choice(range(-8, -3))
        y0 = rng.choice(range(-6, 7))
        pts = _walk(rng, pattern, x0, y0)
        try:
            F = features(pts, ends)
        except ValueError:
            continue
        if _good(F, need_xints) and extra(F):
            return F
    raise RuntimeError("no graph")


def _ext_list(lst):
    return ", ".join(pt(p) for p in lst) if lst else "none"


def _feature_answers(F, name):
    lo, hi, lc, rc = F["domain"]
    rlo, rhi, rlc, rrc = F["range"]
    xi = ", ".join(m(f"({num(t)}, 0)") for t in F["xints"])
    gmax = (f"global maximum value {m(num(F['gmax']))}, at {m('x = ' + ', '.join(num(p[0]) for p in F['pts'] if p[1] == F['gmax'] and (p != F['pts'][0] or F['ends'][0] == 'closed') and (p != F['pts'][-1] or F['ends'][1] == 'closed')))}"
            if F["gmax"] is not None else "no global maximum")
    gmin = (f"global minimum value {m(num(F['gmin']))}, at {m('x = ' + ', '.join(num(p[0]) for p in F['pts'] if p[1] == F['gmin'] and (p != F['pts'][0] or F['ends'][0] == 'closed') and (p != F['pts'][-1] or F['ends'][1] == 'closed')))}"
            if F["gmin"] is not None else "no global minimum")
    return [
        ("Domain", m(interval_tex(lo, hi, lc, rc))),
        ("Range", m(interval_tex(rlo, rhi, rlc, rrc))),
        (f"{m('x')}-intercept(s)", xi or "none"),
        (f"{m('y')}-intercept", m(f"(0, {num(F['yint'])})")),
        ("Local maxima and minima",
         f"local max at {m(_ext_list(F['lmax']))}; local min at {m(_ext_list(F['lmin']))}"),
        ("Global maximum and minimum", f"{gmax}; {gmin}"),
        ("Increasing", m(union_tex(F["inc"])) if F["inc"] else "nowhere"),
        ("Decreasing", m(union_tex(F["dec"])) if F["dec"] else "nowhere"),
    ]


# --------------------------------------------------------------------------
# FN3.b (floor): CheckIt task 2 — read every feature from a graph
# --------------------------------------------------------------------------
def read_graph(rng, fname_tag):
    G = rng.choice(["g", "k"])
    ends = (rng.choice(["closed", "open"]), rng.choice(["closed", "open"]))
    pattern = rng.choice([["d", "u", "d", "u"], ["u", "d", "u", "d"], ["d", "u", "u", "d", "u"], ["u", "d", "d", "u", "d"]])
    F = _make(rng, pattern, ends, need_xints=2)
    fig = _fig(F, fname_tag, G)
    ans = _feature_answers(F, G)
    parts = [(f"Find the {lab[0].lower() + lab[1:]}" + (" (in interval notation)." if lab in ("Domain", "Range") else
              " (as open intervals of x-values)." if lab in ("Increasing", "Decreasing") else "."), a) for lab, a in ans]
    parts[6] = ("Where is " + m(G) + " increasing? Use open intervals of " + m("x") + "-values.", ans[6][1])
    parts[7] = ("Where is " + m(G) + " decreasing? Use open intervals of " + m("x") + "-values.", ans[7][1])
    parts[4] = ("Find every local maximum and local minimum (as points).", ans[4][1])
    parts[5] = ("Find the global maximum and global minimum: give each value and where it occurs, or say there is none.", ans[5][1])
    parts[2] = (f"Find the {m('x')}-intercept(s).", ans[2][1])
    parts[3] = (f"Find the {m('y')}-intercept.", ans[3][1])
    return {"stem": f"For the graph of the function {m(G + '(x)')} below, determine each feature.",
            "parts": parts, "figures": [fig], "F": F}


# --------------------------------------------------------------------------
# FN3.a (floor): CheckIt task 1 — sketch from a list of criteria
# --------------------------------------------------------------------------
def sketch_from_criteria(rng, fname_tag, give="increasing", global_at_endpoint=False):
    """global_at_endpoint: the global max sits at a filled right endpoint, strictly above the one
    local max, so students meet "local max" and "global max" as two different points (no ties)."""
    if global_at_endpoint:
        ends = (rng.choice(["closed", "open"]), "closed")
        pattern = ["d", "u", "d", "u"]

        def ok(F):
            top = F["pts"][-1][1]
            return (len(F["lmax"]) == 1 and len(F["lmin"]) == 2 and F["yint"] != 0
                    and all(p[1] != 0 for p in F["lmax"] + F["lmin"])
                    and all(p[1] < top for p in F["pts"][:-1])           # endpoint strictly highest: no tie
                    and F["gmax"] == top and top - F["lmax"][0][1] >= 2)  # clearly above the local max
        F = _make(rng, pattern, ends, need_xints=2, extra=ok)
    else:
        ends = (rng.choice(["closed", "open"]), rng.choice(["closed", "open"]))
        pattern = rng.choice([["d", "u", "d", "u"], ["u", "d", "u", "d"]])
        F = _make(rng, pattern, ends, need_xints=2,
                  extra=lambda F: len(F["lmax"]) + len(F["lmin"]) == 3 and F["yint"] != 0
                  and all(p[1] != 0 for p in F["lmax"] + F["lmin"]))   # clean criteria list: features off the axis
    lo, hi, lc, rc = F["domain"]
    crit = [f"{m('f')} has domain {m(interval_tex(lo, hi, lc, rc))}",
            f"{m('f')} has a {m('y')}-intercept at {m('(0, ' + num(F['yint']) + ')')}",
            f"{m('f')} has {m('x')}-intercepts at " + ", ".join(m(f"({num(t)}, 0)") for t in F["xints"])]
    ext = sorted([(p, "max") for p in F["lmax"]] + [(p, "min") for p in F["lmin"]])
    crit += [f"{m('f')} has a local {k} at {m(pt(p))}" for p, k in ext]
    if global_at_endpoint:
        top = F["pts"][-1]
        crit.append(f"the global maximum value of {m('f')} is {m(num(top[1]))}, and it occurs only at {m('x = ' + num(top[0]))}")
    runs = F["inc"] if give == "increasing" else F["dec"]
    crit.append(f"{m('f')} is {give} on {m(union_tex(runs))}")
    other = "decreasing" if give == "increasing" else "increasing"
    lst = "<ul>" + "".join(f"<li>{c}</li>" for c in crit) + "</ul>"
    fig = _fig(F, fname_tag + "-example", "f", table=False)
    fig["label"] = "One example graph"
    answer = (f"Answers will vary. One example: connect the points {', '.join(m(pt(p)) for p in F['pts'])} with straight segments, "
              f"using {'a filled' if F['ends'][0] == 'closed' else 'an open'} dot at the left end and "
              f"{'a filled' if F['ends'][1] == 'closed' else 'an open'} dot at the right end (the example graph follows). "
              f"In this example, {m('f')} is also {other} on {m(union_tex(F['dec'] if give == 'increasing' else F['inc']))}. "
              f"Check your own sketch against every criterion in the list.")
    sketch_prompt = ("Sketch the graph. (You may instead describe it as an ordered list of points, saying which "
                     "endpoints are open or filled and how consecutive points are connected, for example by straight segments.)")
    parts = [(sketch_prompt, answer)]
    if global_at_endpoint:
        top, lm = F["pts"][-1], F["lmax"][0]
        labels = (f" Labels on this example: {m('x')}-intercepts " + " and ".join(m(f"({num(t)}, 0)") for t in F["xints"])
                  + f"; {m('y')}-intercept {m('(0, ' + num(F['yint']) + ')')}; local min "
                  + " and ".join(m(pt(p)) for p in F["lmin"]) + f"; local max {m(pt(lm))}; global maximum at {m(pt(top))}.")
        parts = [
            (sketch_prompt, answer + labels),
            (f"Explain why {m(pt(top))} gives the global maximum but is not a local maximum, and why {m(pt(lm))} is a "
             "local maximum but not the global maximum.",
             f"{m(pt(top))} is a filled endpoint, so it is on the graph, and its height {m(num(top[1]))} is the largest output "
             f"anywhere, so the global maximum value is {m(num(top[1]))}, and it occurs at {m('x = ' + num(top[0]))}. "
             f"It is not a local maximum, because an endpoint has neighbors on "
             f"only one side. {m(pt(lm))} is higher than the points near it on both sides, so it is a local maximum, but it "
             f"is not the global maximum, because {m(num(top[1]))} is higher than {m(num(lm[1]))}."),
        ]
    return {"stem": ("On a coordinate plane large enough to show every feature, sketch the graph " + m("y = f(x)") +
                     " of a function that meets <em>all</em> of the following criteria. Label and briefly explain how each "
                     "criterion is visible on your graph. (You do not need a formula.)" + lst),
            "parts": parts,
            "figures": [], "answer_figures": [fig], "F": F}


def sketch_from_criteria_dec(rng, fname_tag):
    return sketch_from_criteria(rng, fname_tag, give="decreasing")


# --------------------------------------------------------------------------
# FN3.c (assessment): where an extremum occurs vs. its value
# --------------------------------------------------------------------------
def occurs_vs_value(rng, fname_tag):
    G = "p"
    F = _make(rng, ["u", "d", "u"], ("closed", "closed"), need_xints=1,
              extra=lambda F: F["gmax"] is not None and F["gmin"] is not None and
              len([p for p in F["pts"] if p[1] == F["gmax"]]) == 1 and len([p for p in F["pts"] if p[1] == F["gmin"]]) == 1
              and F["gmax"] not in [p[0] for p in F["pts"]] and F["pts"][-1][1] == F["gmax"] and F["gmin"] == F["lmin"][0][1])
    fig = _fig(F, fname_tag, G)
    top = [p for p in F["pts"] if p[1] == F["gmax"]][0]
    bot = [p for p in F["pts"] if p[1] == F["gmin"]][0]
    lm = F["lmax"][0]
    parts = [
        (f"The point {m(pt(lm))} is higher than every nearby point. Is it the global maximum? Explain.",
         f"No. It is a local maximum (value {m(num(lm[1]))}, at {m('x = ' + num(lm[0]))}), but the filled endpoint {m(pt(top))} is higher. "
         f"Its value {m(num(top[1]))} is the largest output on the whole graph."),
        (f"At what value of {m('x')} does the global maximum occur?", m(f"x = {num(top[0])}")),
        ("What is the global maximum value?", m(num(top[1]))),
        (f"Give the global minimum as a value, as an {m('x')}-location, and as a point.",
         f"Value {m(num(bot[1]))}; occurs at {m('x = ' + num(bot[0]))}; point {m(pt(bot))}. It is also a local minimum."),
    ]
    return {"stem": f"Use the graph of {m(G + '(x)')} below.", "parts": parts, "figures": [fig], "F": F}


# --------------------------------------------------------------------------
# FN3.d (assessment): constant stretch, corner, open dot
# --------------------------------------------------------------------------
def flat_and_corner(rng, fname_tag):
    G = "q"
    pat = rng.choice([["f", "u", "u", "d", "u"], ["d", "f", "u", "u", "d"], ["u", "d", "d", "f", "u"]])
    def ok(F):
        s = F["slopes"]
        corner = any(s[i] * s[i + 1] > 0 and s[i] != s[i + 1] for i in range(len(s) - 1))
        return corner and len(F["con"]) == 1 and (F["lmax"] or F["lmin"])
    F = _make(rng, pat, (rng.choice(["closed", "open"]), "open"), need_xints=1, extra=ok)
    fig = _fig(F, fname_tag, G)
    s = F["slopes"]
    ci = [i for i in range(len(s) - 1) if s[i] * s[i + 1] > 0 and s[i] != s[i + 1]][0]
    corner, up = F["pts"][ci + 1], s[ci] > 0
    parts = [
        (f"Where is {m(G)} constant? Use open intervals of {m('x')}-values.", m(union_tex(F["con"]))),
        (f"Where is {m(G)} increasing? Where is it decreasing? Use open intervals of {m('x')}-values.",
         f"Increasing on {m(union_tex(F['inc']))}; decreasing on {m(union_tex(F['dec'])) if F['dec'] else 'nowhere'}."),
        (f"The graph changes steepness at {m(pt(corner))}. Is that point a local maximum or minimum? Explain.",
         f"Neither. Nearby points to the left of {m(pt(corner))} are {'lower' if up else 'higher'} and nearby points "
         f"to the right are {'higher' if up else 'lower'}, so it is neither higher than all of its neighbors nor lower than "
         "all of them. (The graph only changes steepness there.)"),
        ("List every local maximum and local minimum as points.",
         f"Local max at {m(_ext_list(F['lmax']))}; local min at {m(_ext_list(F['lmin']))}. "
         "Points on the flat stretch are not local extrema, because nearby points have the same height."),
    ]
    return {"stem": f"Use the graph of {m(G + '(x)')} below.", "parts": parts, "figures": [fig], "F": F}


def _ray_reason(F):
    """Say what each arrow end actually does (it is unbounded in ONE direction only)."""
    out = []
    for side, e, s_ in (("left", F["ends"][0], F["slopes"][0]), ("right", F["ends"][1], F["slopes"][-1])):
        if e != "ray" or s_ == 0:
            continue
        goes_up = (s_ > 0) == (side == "right")
        out.append(f"The {side} arrow continues {'upward' if goes_up else 'downward'} without bound, so there is no "
                   f"global {'maximum' if goes_up else 'minimum'}.")
    if F["gmin"] is not None:
        out.append(f"The lowest height the graph reaches is {m(num(F['gmin']))}.")
    if F["gmax"] is not None:
        out.append(f"The highest height the graph reaches is {m(num(F['gmax']))}.")
    return " ".join(out)


# --------------------------------------------------------------------------
# FN3.e (assessment): unbounded ends (arrows)
# --------------------------------------------------------------------------
def rays_graph(rng, fname_tag):
    G = "r"
    pat = rng.choice([["u", "d", "u"], ["d", "u", "d"], ["d", "u"], ["u", "d"]])
    left = rng.choice(["closed", "ray"])
    F = _make(rng, pat, (left, "ray"), need_xints=1)
    fig = _fig(F, fname_tag, G)
    lo, hi, lc, rc = F["domain"]
    rlo, rhi, rlc, rrc = F["range"]
    gmax = f"global max value {m(num(F['gmax']))}" if F["gmax"] is not None else "no global max"
    gmin = f"global min value {m(num(F['gmin']))}" if F["gmin"] is not None else "no global min"
    parts = [
        ("What is the domain? Use interval notation.", m(interval_tex(lo, hi, lc, rc))),
        ("What is the range? Use interval notation.", m(interval_tex(rlo, rhi, rlc, rrc))),
        ("Does the function have a global maximum? A global minimum? Explain using the arrows.",
         f"{gmax[0].upper() + gmax[1:]}; {gmin}. " + _ray_reason(F)),
        (f"Where is the function increasing? Decreasing? Use open intervals of {m('x')}-values.",
         f"Increasing on {m(union_tex(F['inc'])) if F['inc'] else 'nowhere'}; decreasing on {m(union_tex(F['dec'])) if F['dec'] else 'nowhere'}."),
    ]
    return {"stem": f"The arrows on the graph of {m(G + '(x)')} show that the graph continues without bound.",
            "parts": parts, "figures": [fig], "F": F}


# --------------------------------------------------------------------------
# FN3.f (assessment): features from a verbal description (no picture)
# --------------------------------------------------------------------------
def verbal_features(rng):
    G = "w"
    a = rng.choice([-6, -5, -4]); b = rng.choice([4, 5, 6])
    c = rng.choice([v for v in range(a + 2, b - 1)])
    ylow = rng.choice([-7, -6, -5, -4])
    ya, yb = rng.choice(range(ylow + 2, 6)), rng.choice(range(ylow + 2, 9))
    while ya == yb:
        yb = rng.choice(range(ylow + 2, 9))
    F = features([(a, ya), (c, ylow), (b, yb)], ("closed", "closed"))
    assert F["gmin"] == ylow and F["gmax"] == max(ya, yb) and F["lmin"] == [(c, ylow)]
    hiP = (a, ya) if ya > yb else (b, yb)
    stem = (f"A function {m(G)} is defined on {m(f'[{a}, {b}]')}. Its graph decreases from {m(f'x = {a}')} to {m(f'x = {c}')}, "
            f"then increases from {m(f'x = {c}')} to {m(f'x = {b}')}. The endpoints are {m(f'({a}, {ya})')} and {m(f'({b}, {yb})')}, "
            f"and the turning point is {m(f'({c}, {ylow})')}. Its graph is one unbroken curve. (No graph is given; sketch one if it helps.)")
    parts = [
        (f"Give the increasing and decreasing intervals as open intervals of {m('x')}-values.", f"Decreasing on {m(f'({a}, {c})')}; increasing on {m(f'({c}, {b})')}."),
        ("Give the range in interval notation.", m(f"[{ylow}, {max(ya, yb)}]")),
        ("State the global maximum and minimum: each value and where it occurs.",
         f"Global max value {m(max(ya, yb))}, at {m(f'x = {hiP[0]}')} (a filled endpoint); global min value {m(ylow)}, at {m(f'x = {c}')}."),
        ("Does the function have a local maximum? Explain.",
         "No. The graph only changes direction once, at a low point; the only other candidates are the endpoints, "
         f"and an endpoint is never a local extremum. (The turning point {m(f'({c}, {ylow})')} is a local minimum.)"),
    ]
    return {"stem": stem, "parts": parts, "figures": [], "F": F}


# --------------------------------------------------------------------------
# Spot the Slip: an endpoint counted as a local maximum
# --------------------------------------------------------------------------
def slip_endpoint_local(rng, fname_tag):
    G = "s"
    F = _make(rng, ["u", "d", "u"], ("closed", "closed"), need_xints=1,
              extra=lambda F: F["pts"][-1][1] > F["lmax"][0][1] and F["pts"][0][1] < F["lmin"][0][1])
    fig = _fig(F, fname_tag, G)
    end = F["pts"][-1]
    lm, ln = F["lmax"][0], F["lmin"][0]
    work = ("<div style='border-left: 4px solid #b5651d; padding: 6px 12px; margin: 8px 0; background: #fbf4ec;'>"
            "<p style='margin: 0 0 4px 0;'><em>A student's work:</em></p>"
            f"<p style='margin: 0;'>Local maxima: {m(pt(lm))} and {m(pt(end))}.<br/>"
            f"Local minimum: {m(pt(ln))}.<br/>"
            f"Global maximum value {m(num(end[1]))}, at {m('x = ' + num(end[0]))}.</p></div>")
    parts = [
        ("Find the slip in the student's work and explain it in a sentence.",
         f"{m(pt(end))} is an endpoint, and an endpoint is never a local maximum or minimum: there are no points on its right to compare with."),
        ("Give the corrected list of local maxima.", f"Only {m(pt(lm))}. (The global maximum value is still {m(num(end[1]))}, attained at {m('x = ' + num(end[0]))}.)"),
    ]
    return {"stem": f"A student listed the local extrema and the global maximum of {m(G + '(x)')}, graphed below.{work}",
            "parts": parts, "figures": [fig], "F": F}


# --------------------------------------------------------------------------
# Bridge (proposed): sign of the slope <-> increasing/decreasing
# --------------------------------------------------------------------------
def slope_sign_bridge(rng):
    F_ = "f"
    c0 = rng.choice([1, 2, 3])
    k = rng.choice([-3, -1, 2, 4])
    f = (x - c0) ** 2 + k
    pairs = [(c0 - 1, c0 - sp.Rational(1, 2)), (c0 - sp.Rational(1, 2), c0), (c0, c0 + sp.Rational(1, 2)), (c0 + sp.Rational(1, 2), c0 + 1)]
    rows = []
    for a_, b_ in pairs:
        s = (f.subs(x, b_) - f.subs(x, a_)) / (b_ - a_)
        rows.append((a_, b_, sp.nsimplify(s)))
    assert all(r[2] < 0 for r in rows[:2]) and all(r[2] > 0 for r in rows[2:])
    tbl = ", ".join(m(f"[{sp.latex(a_)}, {sp.latex(b_)}]") for a_, b_, _ in rows)
    ans_slopes = "; ".join(f"{m(f'[{sp.latex(a_)}, {sp.latex(b_)}]')}: {m(sp.latex(s))}" for a_, b_, s in rows)
    parts = [
        (f"For each interval, find the slope of the <em>secant line</em> through the two points of the graph of {m(F_)} at its endpoints: {tbl}.",
         ans_slopes + "."),
        ("What do you notice about the signs to the left and to the right of " + m(f"x = {c0}") + "?",
         f"Negative on the intervals to the left of {m(c0)}, positive on those to the right: the graph is falling, then rising. "
         f"(The graph is a parabola with vertex {m(f'({c0}, {k})')}, so in fact {m(F_)} is decreasing on {m(f'(-\\infty, {c0})')} and increasing on {m(f'({c0}, \\infty)')}.)"),
        (f"What feature of the graph is at {m(f'x = {c0}')}?",
         f"A local minimum, which here is also the global minimum: the vertex {m(f'({c0}, {k})')}. Since {m(f'(x - {c0})^2 \\ge 0')}, "
         f"{m(F_ + f'(x) \\ge {k}')} with equality only at {m(f'x = {c0}')}. The secant slopes changing from negative to positive "
         "on the sampled intervals is what this looks like up close."),
    ]
    return {"stem": f"Let {m(F_ + '(x) = ' + sp.latex(f))}.", "parts": parts, "figures": [],
            "bridge_note": "Increasing/decreasing match the sign of the secant slopes (average rates of change) and, later, of the tangent slope (the derivative); a local extremum is where that sign changes"}


TEMPLATES = {
    "read_graph": read_graph,
    "sketch_from_criteria": sketch_from_criteria,
    "sketch_from_criteria_dec": sketch_from_criteria_dec,
    "occurs_vs_value": occurs_vs_value,
    "flat_and_corner": flat_and_corner,
    "rays_graph": rays_graph,
    "verbal_features": verbal_features,
    "slip_endpoint_local": slip_endpoint_local,
    "slope_sign_bridge": slope_sign_bridge,
}
