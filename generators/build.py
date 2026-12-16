"""Build LibreTexts pages from the bank.

    python3 generators/build.py ch1 FN2

Writes
  build/book/<chapter>-<section>-<outcome>.html     paste into LibreTexts (no proposed problems)
  build/review/<chapter>-<outcome>-review.html       for review: tags, seeds, and proposed bridges
  build/preview/<chapter>-<section>-<outcome>.html   the book page wrapped with MathJax, to open in a browser
"""
import importlib
import re
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from common import rng_for  # noqa: E402
from packet import check_lock, write_packet, write_page_review  # noqa: E402

TIERS = [
    ("floor", "CheckIt Practice", "Same kinds of questions, wording, and answer forms as CheckIt."),
    ("assessment", "Putting It Together Practice", "The same skills, combined into multi-part problems and new formats."),
    ("slip", "Spot the Slip", "Find the error, fix it, and explain your thinking."),
    ("bridge", "Looking Ahead to Calculus", "An idea from this section that grows into calculus."),
]
# Markup follows Dr. Romero's LibreTexts exercise template (box-exercise sections,
# \PageIndex numbering, <dl> Answer blocks, lower-alpha <ol> for parts).
ANSWER = "<dl>\n    <dt><strong class=\"emphasis bold\">Answer</strong></dt>\n    <dd>\n    {body}\n    </dd>\n</dl>"
SOLUTION = "<dl>\n    <dt><strong class=\"emphasis bold\">Solution</strong></dt>\n    <dd>\n    {body}\n    </dd>\n</dl>"


def figures_of(out):
    """A problem may carry one `figure` (FN2 style) or a list of `figures`."""
    if out.get("figures"):
        return out["figures"]
    return [out["figure"]] if out.get("figure") else []


def table_meta(f):
    """Headers, caption and toggle label for a figure's data table."""
    if f.get("table_headers"):
        return f["table_headers"], f["table_caption"], f.get("table_toggle", "Table of points for the graph")
    nm = f["name"]  # FN2 graph-reading tables
    return ([r"\(x\)", f"\\({nm}(x)\\)"], f"Values of \\({nm}(x)\\) on the graph, every 0.5 unit",
            f"Table of values for the graph of \\({nm}\\)")


def render_problem(n, prob, out, review=False, tag=None):
    legend_tag = f" ({tag})" if tag else ""
    html = ['<section class="box-exercise">',
            f'<h5 class="box-legend"><span class="lt-icon-default">Exercise \\(\\PageIndex{{{n}}}\\)</span>{legend_tag}</h5>', ""]
    if review:
        it = prob["item_type"]
        it = ", ".join(it) if isinstance(it, list) else it
        html.append(f"<p style=\"font-size: 0.85em; color: #555;\">[{prob['id']} · {it} · "
                    f"{prob['template']} · seed {prob['seed']} · {prob['status']}]</p>")
        if prob["status"] == "proposed":
            html.append("<p style=\"border: 2px dashed #b5651d; padding: 6px 10px; color: #8a4513;\">"
                        f"<strong>PROPOSED: needs your approval.</strong> Calculus idea: {prob.get('bridge_note', '')}</p>")
    stem = out["stem"]
    blocks = [stem.index(t) for t in ("<div", "<ul", "<ol", "<table") if t in stem]
    if blocks:  # block content (student work, criteria lists) can't sit inside <p> (WCAG 4.1.1)
        i = min(blocks)
        html.append(f"<p>{stem[:i]}</p>")
        html.append(stem[i:])
    elif stem.strip():
        html.append(f"<p>{stem}</p>")
    figs = figures_of(out)
    for f in figs:
        if f.get("label"):
            html.append(f"<p><strong>{f['label']}</strong></p>")
        html.append(f"<p><img alt=\"{f['alt']}\" src=\"{f['url']}\" style=\"max-width: 480px; width: 100%;\" /></p>")
        if f.get("table"):
            heads, caption, toggle = table_meta(f)
            toggle = f"{toggle} (Exercise {n})"
            caption = f"Exercise {n}: {caption}"
            rows = "\n".join("        <tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in f["table"])
            th = "".join(f"<th scope=\"col\">{h}</th>" for h in heads)
            html.append(
                f"<dl>\n    <dt><strong class=\"emphasis bold\">{toggle}</strong></dt>\n    <dd>\n"
                f"    <table border=\"1\" cellpadding=\"8\">\n"
                f"        <caption>{caption}</caption>\n"
                f"        <thead><tr>{th}</tr></thead>\n"
                f"        <tbody>\n{rows}\n        </tbody>\n    </table>\n    </dd>\n</dl>")
    parts = out["parts"]
    if len(parts) == 1:
        if parts[0][0].strip():  # a single prompt may live in the stem instead (before a figure)
            html.append(f"<p>{parts[0][0]}</p>")
        ans = f"<p>{parts[0][1]}</p>"
    else:
        html.append('<ol start="1" type="a" style="list-style-type: lower-alpha;">\n'
                    + "\n".join(f"    <li>{p}</li>" for p, _ in parts) + "\n</ol>")
        ans = "\n    ".join(f"<p>{'abcdefgh'[i]}) {an}</p>" for i, (_, an) in enumerate(parts))
    for af in out.get("answer_figures") or []:  # e.g. one example graph for a sketch problem
        ans += (f"\n    <p><strong>{af.get('label', 'Example')}</strong></p>"
                f"\n    <p><img alt=\"{af['alt']}\" src=\"{af['url']}\" style=\"max-width: 480px; width: 100%;\" /></p>")
    html.append("")
    html.append(ANSWER.format(body=ans))
    if prob.get("solution"):  # reserved: worked solutions appear only when filled in
        html.append(SOLUTION.format(body=prob["solution"]))
    html.append("</section>")
    return math_safe("\n".join(html))


def math_safe(s):
    """Inside \\( \\) math, write < and > as \\lt and \\gt so no bare '<' reaches the HTML."""
    return re.sub(r"\\\((.*?)\\\)", lambda mt: r"\(" + mt.group(1).replace("<", r"\lt ").replace(">", r"\gt ") + r"\)", s, flags=re.S)


def _banks(b):
    return b if isinstance(b, list) else [b]


def _codes(banks):
    codes = [k["outcome"] for k in banks]
    return codes[0] if len(codes) == 1 else ", ".join(codes[:-1]) + " & " + codes[-1]


def page_title(bank):
    """'1.2 FN2 Written Practice Set'; several outcomes: '1.2 FN2 & FN3 Written Practice Set'."""
    banks = _banks(bank)
    return f"{banks[0]['section']} {_codes(banks)} Written Practice Set"


def header(bank):
    """Objective(s) + self-regulated learning frame (plan / monitor). Wording mirrors the
    Learning Reflection & Self-Efficacy Report so students hear one consistent message."""
    banks = _banks(bank)
    many = len(banks) > 1
    objs = "".join(f"<p><strong>{k['outcome']}: {k['objective']}</strong></p>\n\n" for k in banks)
    also = "".join(f"<p><strong>Also practiced in this section:</strong> {k['also_practiced']}</p>\n\n"
                   for k in banks if k.get("also_practiced"))
    links = " and ".join(f"<a href=\"{k['checkit']}\">CheckIt {k['outcome']}</a>" for k in banks)
    return (f"<h4><strong>Student Learning Objective{'s' if many else ''}</strong></h4>\n\n"
            + objs + also +
            "<h4>How to Use This Set</h4>\n\n"
            "<p>This is active practice. Work each problem fully on paper <strong>before</strong> opening the Answer. "
            "Struggling first is how learning sticks. As you go, mark each problem "
            "<strong>&#10003; got it</strong>, <strong>? unsure</strong>, or <strong>&#10007; not yet</strong>.</p>\n\n"
            f"<p><strong>CheckIt Practice</strong> matches the CheckIt problems for {'these outcomes' if many else 'this outcome'}. "
            "<strong>Putting It Together Practice</strong> uses the same skills in multi-part problems and new formats. "
            "<strong>Spot the Slip</strong> asks you to find and fix an error. "
            + ("<strong>Looking Ahead to Calculus</strong> shows where an idea is headed. "
               if any(p["tier"] == "bridge" and p["status"] != "proposed" for k in banks for p in k["problems"]) else "")
            + (f"Each exercise is labeled with its outcome. " if many else "")
            + f"For unlimited practice with new numbers, use {links}.</p>\n\n"
            "<h4>Before You Start</h4>\n\n"
            f"<p>How confident are you with {'these outcomes' if many else 'this outcome'} right now: <em>ready</em>, <em>getting there</em>, "
            "or <em>not there yet</em>? Write it at the top of your paper. You will compare at the end.</p>"
            + "".join("\n\n<section class=\"box-note\">\n<h5 class=\"box-legend\"><span class=\"lt-icon-default\">"
                      f"Remember{' (' + k['outcome'] + ')' if many else ''}</span></h5>\n\n<p>{k['reminder']}</p>\n</section>"
                      for k in banks if k.get("reminder")))


def footer(bank):
    """Monitor -> reflect hand-off, using the course's hurdle types and strategies list."""
    return ("<h4>After You Finish</h4>\n\n"
            "<ul>\n"
            "    <li><strong>Look back.</strong> For each <strong>&#10007; not yet</strong> or <strong>? unsure</strong>, name the hurdle: conceptual gap, setup error, "
            "notation, or calculation slip.</li>\n"
            "    <li><strong>Compare.</strong> How does your confidence now compare with when you started?</li>\n"
            "    <li><strong>Choose a next step:</strong> reread the notes or textbook section, work the CheckIt problems, "
            "watch a video, use AI to troubleshoot (not to get the answer), visit the Math Center, "
            "or compare steps with a classmate.</li>\n"
            "</ul>")


PREVIEW_WRAP = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{t}</title>"
                "<meta name='viewport' content='width=device-width, initial-scale=1'>"
                "<script>window.MathJax={{tex:{{macros:{{PageIndex:['#1',1]}}}}}};</script><script src='https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.min.js'></script>"
                "<style>section.box-exercise{{border:1px solid #9bb;border-radius:6px;padding:4px 16px;margin:14px 0}}h5.box-legend{{background:#e8f1f2;margin:0 -16px 8px;padding:6px 16px}}</style></head><body style='max-width: 820px; margin: 24px auto; padding: 0 16px; font-family: Georgia, serif; line-height: 1.5;'>"
                "{b}</body></html>")


def build(chapter, outcome):
    bank = yaml.safe_load(open(os.path.join(ROOT, "bank", chapter, f"{outcome}.yaml")))
    gen = importlib.import_module(bank["generator"])
    outputs = {}
    for prob in bank["problems"]:
        fn = gen.TEMPLATES[prob["template"]]
        args = dict(prob.get("args") or {})
        if "fname_tag" in fn.__code__.co_varnames[:fn.__code__.co_argcount]:
            args["fname_tag"] = prob["id"]
        outputs[prob["id"]] = fn(rng_for(prob["seed"]), **args)
    check_lock(ROOT, chapter, bank, outputs)  # stop if audited content would change

    def page(review):
        body = [header(bank)]
        n = 0
        for tier, label, desc in TIERS:
            probs = [p for p in bank["problems"] if p["tier"] == tier and (review or p["status"] != "proposed")]
            if not probs:
                continue
            body.append(f"\n<h4>{label}</h4>\n\n<p><em>{desc}</em></p>\n")
            for p in probs:
                n += 1
                body.append(render_problem(n, p, outputs[p["id"]], review))
        body.append(footer(bank))
        return "\n\n".join(body)

    stem = f"{chapter}-{bank['section']}-{outcome}"
    os.makedirs(os.path.join(ROOT, "build", "book"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "build", "review"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "build", "preview"), exist_ok=True)
    book = page(review=False)
    open(os.path.join(ROOT, "build", "book", stem + ".html"), "w").write(book + "\n")
    wrap = PREVIEW_WRAP
    _unused = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{t}</title>"
            "<meta name='viewport' content='width=device-width, initial-scale=1'>"
            "<script>window.MathJax={{tex:{{macros:{{PageIndex:['#1',1]}}}}}};</script><script src='https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.min.js'></script>"
            "<style>section.box-exercise{{border:1px solid #9bb;border-radius:6px;padding:4px 16px;margin:14px 0}}h5.box-legend{{background:#e8f1f2;margin:0 -16px 8px;padding:6px 16px}}</style></head><body style='max-width: 820px; margin: 24px auto; padding: 0 16px; font-family: Georgia, serif; line-height: 1.5;'>"
            "{b}</body></html>")
    title = page_title(bank)
    open(os.path.join(ROOT, "build", "preview", stem + ".html"), "w").write(
        wrap.format(t=title, b=f"<h1 style='font-size: 1.6em;'>{title}</h1>\n" + book))
    open(os.path.join(ROOT, "build", "review", f"{chapter}-{outcome}-review.html"), "w").write(
        wrap.format(t=f"{outcome} review", b=page(review=True)))
    pk = write_packet(ROOT, chapter, bank, outputs)
    rv, _ = write_page_review(ROOT, chapter, [bank], outputs, TIERS, header(bank), footer(bank), title,
                              f"{chapter}-{bank['section']}-{outcome}")
    print(f"page review: {os.path.relpath(rv, ROOT)}")
    print(f"audit packet: {os.path.relpath(pk, ROOT)}")
    print(f"built {stem}: {sum(p['status'] != 'proposed' for p in bank['problems'])} problems in book, "
          f"{sum(p['status'] == 'proposed' for p in bank['problems'])} proposed")
    return outputs


def build_section(chapter, section):
    """One LibreTexts page per section: every outcome whose YAML has this section,
    under the four group headings, numbered continuously, each exercise tagged."""
    import glob
    banks = []
    for path in sorted(glob.glob(os.path.join(ROOT, "bank", chapter, "*.yaml"))):
        bk = yaml.safe_load(open(path))
        if str(bk["section"]) == section:
            banks.append(bk)
    if not banks:
        raise SystemExit(f"no outcomes in section {section}")
    outputs = {}
    for bk in banks:  # per-outcome build: locks, review page and audit packet
        outputs.update(build(chapter, bk["outcome"]))
    many = len(banks) > 1

    def page(review):
        body = [header(banks)]
        n = 0
        for tier, label, desc in TIERS:
            probs = [(bk, p) for bk in banks for p in bk["problems"]
                     if p["tier"] == tier and (review or p["status"] != "proposed")]
            if not probs:
                continue
            body.append(f"\n<h4>{label}</h4>\n\n<p><em>{desc}</em></p>\n")
            for bk, p in probs:
                n += 1
                body.append(render_problem(n, p, outputs[p["id"]], review, tag=bk["outcome"] if many else None))
        body.append(footer(banks[0]))
        return "\n\n".join(body)

    stem = f"{chapter}-{section}"
    title = page_title(banks)
    book = page(review=False)
    open(os.path.join(ROOT, "build", "book", stem + ".html"), "w").write(book + "\n")
    wrap = PREVIEW_WRAP
    open(os.path.join(ROOT, "build", "preview", stem + ".html"), "w").write(
        wrap.format(t=title, b=f"<h1 style='font-size: 1.6em;'>{title}</h1>\n" + book))
    open(os.path.join(ROOT, "build", "review", f"{stem}-review.html"), "w").write(
        wrap.format(t=f"{title} (review)", b=f"<h1 style='font-size: 1.6em;'>{title} (review copy)</h1>\n" + page(review=True)))
    write_page_review(ROOT, chapter, banks, outputs, TIERS, header(banks), footer(banks[0]), title, stem)
    print(f"SECTION {title}: build/book/{stem}.html")


if __name__ == "__main__":
    if "." in sys.argv[2]:
        build_section(sys.argv[1], sys.argv[2])
    else:
        build(sys.argv[1], sys.argv[2])
