"""Lock file for audited problems + Markdown audit packet.

LOCK: problems with status `audited` or `published` are frozen. Their rendered
text is fingerprinted in bank/<chapter>/<OUTCOME>.lock.json. If a template change
would alter a frozen problem, the build stops. To change one on purpose, set its
status back to `draft` (or delete its lock entry), rebuild, and re-audit.

PACKET: build/audit/<chapter>-<OUTCOME>/
  problems.md  : problems only (the reviewer solves these blind)
  key.md       : answers + item type + tier, compared after solving
  figures/     : graph images the reviewer must see
"""
import hashlib
import html
import json
import os
import re
import shutil

FROZEN = ("audited", "published")


def _text(out):
    d = {"stem": out["stem"], "parts": out["parts"], "figure": (out.get("figure") or {}).get("alt")}
    if out.get("figures"):  # multi-figure problems (FN1+); FN2 hashes are unchanged
        d["figures"] = [f["alt"] for f in out["figures"]]
    return json.dumps(d, sort_keys=True)


def check_lock(root, chapter, bank, outputs):
    path = os.path.join(root, "bank", chapter, f"{bank['outcome']}.lock.json")
    lock = json.load(open(path)) if os.path.exists(path) else {}
    changed, added = [], []
    for p in bank["problems"]:
        if p["status"] not in FROZEN:
            continue
        digest = hashlib.sha256(_text(outputs[p["id"]]).encode()).hexdigest()
        if p["id"] in lock:
            if lock[p["id"]]["sha256"] != digest:
                changed.append(p["id"])
        else:
            lock[p["id"]] = {"sha256": digest, "template": p["template"], "seed": p["seed"]}
            added.append(p["id"])
    if changed:
        raise SystemExit(f"LOCKED problems would change: {', '.join(changed)}. "
                         "A template edit altered audited content. Revert it, or set these back to "
                         "`draft`, rebuild and re-audit.")
    if added:
        json.dump(lock, open(path, "w"), indent=2, sort_keys=True)
        print(f"locked: {', '.join(added)}")


def _table_md(mt):
    t = mt.group(0)
    cap = re.search(r"<caption>(.*?)</caption>", t, re.S)
    rows = [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S) for r in re.findall(r"<tr>(.*?)</tr>", t, re.S)]
    md = (f"\n\n*{cap.group(1)}*\n\n" if cap else "\n\n") + "| " + " | ".join(rows[0]) + " |\n|" + "---|" * len(rows[0]) + "\n"
    md += "\n".join("| " + " | ".join(r) + " |" for r in rows[1:]) + "\n\n"
    return md


def to_md(s):
    """HTML + MathJax \\( \\) -> Markdown with $ $ math."""
    s = s.replace(r"\(", "$").replace(r"\)", "$")
    s = re.sub(r"<table.*?</table>", _table_md, s, flags=re.S)
    s = re.sub(r"<li[^>]*>", "\n- ", s)
    s = re.sub(r"</ul>", "\n\n", s)
    s = re.sub(r"<div[^>]*>", "\n\n> ", s)
    s = re.sub(r"<br\s*/?>", "  \n> ", s)
    s = re.sub(r"</?(em)>", "*", s)
    s = re.sub(r"</?(strong)>", "**", s)
    s = re.sub(r"<p[^>]*>", "", s)
    s = re.sub(r"</p>", "\n> ", s) if "> " in s else re.sub(r"</p>", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"(\n> )+$", "", s.strip())
    return html.unescape(s).strip()


TIER_NAME = {"floor": "CheckIt Practice", "assessment": "Putting It Together Practice",
             "slip": "Spot the Slip", "bridge": "Looking Ahead to Calculus"}
ORDER = ["floor", "assessment", "slip", "bridge"]


def write_packet(root, chapter, bank, outputs):
    out_dir = os.path.join(root, "build", "audit", f"{chapter}-{bank['outcome']}")
    fig_dir = os.path.join(out_dir, "figures")
    shutil.rmtree(out_dir, ignore_errors=True)
    os.makedirs(fig_dir)
    probs = sorted(bank["problems"], key=lambda p: ORDER.index(p["tier"]))
    head = (f"# {bank['outcome']} · {bank['title']} (Section {bank['section']})\n\n"
            f"**Objective:** {bank['objective']}\n\n")
    has_figs = any(outputs[q["id"]].get("figure") or outputs[q["id"]].get("figures") for q in probs)
    P = [head + "Solve every problem." + (" Graphs are in `figures/`, named by problem number." if has_figs else "") + "\n"]
    K = [head + "Answer key. Compare it with your own solutions only after solving.\n"]
    for n, p in enumerate(probs, 1):
        o = outputs[p["id"]]
        P.append(f"\n---\n\n## Problem {n}\n\n{to_md(o['stem'])}\n")
        figs = o.get("figures") or ([o["figure"]] if o.get("figure") else [])
        for j, f in enumerate(figs):
            fname = f"problem-{n:02d}.png" if len(figs) == 1 else f"problem-{n:02d}{'abcdefgh'[j]}.png"
            shutil.copy(os.path.join(root, "figures", f["file"]), os.path.join(fig_dir, fname))
            label = f.get("label") or f"Graph for Problem {n}"
            P.append(f"\n**{label}**\n\n![{label}](figures/{fname})\n\n*Alt text (what a screen-reader student hears):* {f['alt']}\n")
            if f.get("table"):
                if f.get("table_headers"):
                    heads, cap = f["table_headers"], f["table_caption"]
                else:
                    heads, cap = ["$x$", f"${f['name']}(x)$"], "Table of values"
                heads = [to_md(h) for h in heads]
                P.append(f"\n*{to_md(cap)} (collapsed toggle on the page):*\n\n| " + " | ".join(heads) + " |\n|" + "---|" * len(heads) + "\n"
                         + "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in f["table"]) + "\n")
        letters = "abcdefgh"
        if len(o["parts"]) == 1:
            P.append(f"\n{to_md(o['parts'][0][0])}\n")
        else:
            P.append("\n" + "\n\n".join(f"{letters[i]}. {to_md(q)}" for i, (q, _) in enumerate(o["parts"])) + "\n")
        it = ", ".join(p["item_type"]) if isinstance(p["item_type"], list) else p["item_type"]
        K.append(f"\n---\n\n## Problem {n}  \n`{p['id']}` · {TIER_NAME[p['tier']]} · item type {it}\n")
        if p.get("bridge_note"):
            K.append(f"\n*Calculus idea:* {p['bridge_note']}\n")
        for j, af in enumerate(o.get("answer_figures") or []):
            fname = f"key-problem-{n:02d}{'abcdefgh'[j]}.png"
            kdir = os.path.join(out_dir, "key-figures")  # kept apart: the blind solver never sees these
            os.makedirs(kdir, exist_ok=True)
            shutil.copy(os.path.join(root, "figures", af["file"]), os.path.join(kdir, fname))
            K.append(f"\n**{af.get('label', 'Example')}** (`key-figures/{fname}`). *Alt text:* {af['alt']}\n")
        if len(o["parts"]) == 1:
            K.append("\n" + to_md(o["parts"][0][1]) + "\n")
            continue
        K.append("\n" + "\n\n".join(f"{letters[i]}) {to_md(a)}" for i, (_, a) in enumerate(o["parts"])) + "\n")
    open(os.path.join(out_dir, "problems.md"), "w").write("".join(P))
    open(os.path.join(out_dir, "key.md"), "w").write("".join(K))
    return out_dir


# ---------------------------------------------------------------------------
# Whole-page review file: everything a student sees, in Markdown, with a
# review prompt for an outside reviewer (math, instructions, formatting).
# ---------------------------------------------------------------------------
def _frame_md(s):
    """Header/footer HTML -> Markdown (headings, links, lists, emphasis)."""
    s = re.sub(r"<h4>(?:<strong>)?(.*?)(?:</strong>)?</h4>", r"\n### \1\n", s)
    s = re.sub(r'<section class="box-note">\s*<h5 class="box-legend"><span class="lt-icon-default">(.*?)</span></h5>\s*<p>(.*?)</p>\s*</section>',
               lambda mt: f"\n\n**{mt.group(1)}** (note box): {mt.group(2)}\n\n", s, flags=re.S)
    s = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", s)
    s = s.replace("&#10003;", "✓").replace("&#10007;", "✗")
    s = to_md(s)
    s = "\n".join(line.strip() for line in s.split("\n"))   # no stray indentation (would render as code)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


REVIEW_PROMPT = """You are reviewing one page of a community college precalculus textbook (Math 172 at
Santa Ana College; book: *Building Toward Calculus*, LibreTexts). Many students are first-generation.
The page is a **Written Practice Set**: students work each problem on paper, then open a hidden
Answer to check. Short answers only (no worked solutions) is intentional.

The page text below is exactly what students see, converted to Markdown. Graphs are attached as
image files named in each exercise; each also shows the alt text a screen-reader student hears and,
for most graphs, a table of values that sits in a collapsed toggle under the graph.
The course conventions sheet (CONVENTIONS.md) is attached too.

Please review three things:

1. **Math content.** Solve every problem yourself before reading its Answer, then compare. Flag any
   answer that is wrong, incomplete, or not the only correct answer, and any problem with no valid
   answer. For graphs, check the image, the alt text and the table agree.
2. **Math instructions.** Is every prompt clear to a first-year student? Flag wording a student could
   read two ways, a missing instruction (for example, which notation to use), a part that gives away
   another part, and anything beyond the stated learning objective.
3. **Text formatting.** Consistent notation and style across the page, following CONVENTIONS.md:
   interval notation, ordered pairs in parentheses, answers listed smallest first, consistent
   capitalization and punctuation, parallel wording of similar prompts, lettering of parts, and
   typos.

Report one row per issue:

| Location (Exercise/part or section) | Category (Math / Instructions / Formatting / Accessibility) | Issue | Suggested fix | Severity (must fix / should fix / optional) |

End with counts by category and a one-line overall verdict. If you find nothing in a category, say so.
"""


def write_page_review(root, chapter, banks, outputs, tiers, header_html, footer_html, title, stem):
    """build/review-md/<stem>-page-review.md plus a zip with the figures it names."""
    import zipfile
    out_dir = os.path.join(root, "build", "review-md")
    os.makedirs(out_dir, exist_ok=True)
    md = [f"# Page review: {title}\n", REVIEW_PROMPT, "\n---\n", f"# {title}\n", "*(Page text as students see it.)*\n",
          _frame_md(header_html) + "\n"]
    figs = []
    n = 0
    many = len(banks) > 1
    letters = "abcdefgh"
    for tier, label, desc in tiers:
        probs = [(bk, p) for bk in banks for p in bk["problems"] if p["tier"] == tier and p["status"] != "proposed"]
        if not probs:
            continue
        md.append(f"\n## {to_md(label)}\n\n*{to_md(desc)}*\n")
        for bk, p in probs:
            n += 1
            o = outputs[p["id"]]
            tag = f" ({bk['outcome']})" if many else ""
            md.append(f"\n### Exercise {n}{tag}\n\n{to_md(o['stem'])}\n")
            fl = o.get("figures") or ([o["figure"]] if o.get("figure") else [])
            for j, f in enumerate(fl):
                fname = f"exercise-{n:02d}{letters[j] if len(fl) > 1 else ''}.png"
                figs.append((f["file"], fname))
                lab = f.get("label") or "Graph"
                md.append(f"\n**{lab}:** attached image `{fname}`  \n*Alt text:* {f['alt']}\n")
                if f.get("table"):
                    heads = f.get("table_headers") or [r"\(x\)", f"\\({f['name']}(x)\\)"]
                    cap = f.get("table_caption") or "Table of values"
                    md.append(f"\n*Collapsed toggle — {to_md(cap)}:*\n\n| " + " | ".join(to_md(h) for h in heads) + " |\n|"
                              + "---|" * len(heads) + "\n" + "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in f["table"]) + "\n")
            if len(o["parts"]) == 1:
                md.append(f"\n{to_md(o['parts'][0][0])}\n")
                ans = to_md(o["parts"][0][1])
            else:
                md.append("\n" + "\n\n".join(f"{letters[i]}. {to_md(q)}" for i, (q, _) in enumerate(o["parts"])) + "\n")
                ans = "\n\n".join(f"{letters[i]}) {to_md(a)}" for i, (_, a) in enumerate(o["parts"]))
            md.append(f"\n**Answer** *(hidden until the student clicks it)*:\n\n{ans}\n")
            afl = o.get("answer_figures") or []
            for j, af in enumerate(afl):
                fname = f"exercise-{n:02d}{letters[j] if len(afl) > 1 else ''}-answer.png"
                figs.append((af["file"], fname))
                md.append(f"\n**{af.get('label', 'Example')}** (inside the Answer): attached image `{fname}`  \n*Alt text:* {af['alt']}\n")
    md.append("\n" + _frame_md(footer_html) + "\n")
    path = os.path.join(out_dir, f"{stem}-page-review.md")
    open(path, "w").write(re.sub(r"\n{3,}", "\n\n", "".join(md)))
    names = [nm for _, nm in figs]
    assert len(names) == len(set(names)), "every image in the review zip needs its own file name"
    zpath = os.path.join(out_dir, f"{stem}-page-review.zip")
    with zipfile.ZipFile(zpath, "w") as z:
        z.write(path, os.path.basename(path))
        z.write(os.path.join(root, "CONVENTIONS.md"), "CONVENTIONS.md")
        for src, name in figs:
            z.write(os.path.join(root, "figures", src), f"figures/{name}")
    return path, zpath
