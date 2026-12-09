"""Writes Jewish History content files (Unit 2 on) and the midterm short answers. Adapted from the Pre-Calc kit's make.py.
Run: python3 scripts/content-src/make.py
Original notes:
Writes every Pre-Calc unit's content files from the u*.py sources in this folder.
Run: python3 scripts/content-src/make.py   (needs sympy: pip install sympy; the sources check answers with it)

Each source module defines:
  DIR      content folder name
  DECKS    [(deck, intro, [(section, intro, [(term, definition, hook, (question, right, [(wrong, why)] * 3, explanation))])])]
  GUIDE    {"flows": [...], "tables": [...], "cheat": [...]}   (flows are worked examples, step by step)
  SETS     [(name, [mcq, ...])]                           practice multiple choice; mcq = (topic, stem, right, [(wrong, why)] * 3, worked)
  WORK     [(id, title, stem, [(k, prompt, model, accept_or_None)])]   show-your-work problems
  BANK     [mcq, ...]                                     hidden midterm bank (the mock draws from it)
  WATCH    markdown text for watch.md
Math is written with ^ for powers (x^2y = x²y, x^(m+n), x^-3, x^(2/3); a bare exponent is digits or one letter) and _ for numeric log bases (log_2); this script
turns them into Unicode so they show on any phone."""
import importlib, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "../../content")
sys.path.insert(0, HERE)
from review import CHEAT, MISSED, MISSED_NOTE, MID_CHEAT  # noqa: E402

def M(s):
    return s


def MM(x):
    return x


BAD = []


def check_choices(where, right, wrongs, strict=False):
    rl, wl = len(right), [len(w[0]) for w in wrongs]
    if strict and not (rl < max(wl) <= max(1.6 * rl, rl + 15)): BAD.append(f"{where}: bank lengths need right < longest wrong <= max(1.6x, +15): {right!r} {[w[0] for w in wrongs]}")
    if not (rl <= max(wl)): BAD.append(f"{where}: right answer is the longest: {right!r} vs {[w[0] for w in wrongs]}")
    if len({right, *[w[0] for w in wrongs]}) != 1 + len(wrongs): BAD.append(f"{where}: repeated choice {right!r} {[w[0] for w in wrongs]}")
    if not all(w[1] for w in wrongs): BAD.append(f"{where}: a wrong choice has no why")


def mcqs(items, prefix, seed, strict=False):
    order = ([0, 1, 2, 3] * len(items))[:len(items)]
    random.Random(seed).shuffle(order)
    out = []
    for i, (topic, stem, right, wrongs, exp) in enumerate(items):
        stem, right, wrongs, exp = MM((stem, right, wrongs, exp))
        check_choices(f"{prefix}{i + 1} ({stem[:50]})", right, wrongs, strict)
        t = order[i]
        opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
        opts.insert(t, right); why.insert(t, "")
        out.append({"id": f"{prefix}{i + 1}", "type": "mcq", "skill": topic, "topic": topic, "stem": stem,
                    "options": opts, "ans": t, "exp": exp, "why": why})
    return out


def build(mod):
    U = importlib.import_module(mod)
    root = os.path.join(ROOT, U.DIR)
    os.makedirs(root, exist_ok=True)
    md, asks, seen = [], {}, set()
    for d, (deck, dintro, secs) in enumerate(U.DECKS, 1):
        md += [f"# Deck {d}: {M(deck)}", "", f"> {M(dintro)}", ""]
        for sname, sintro, cards in secs:
            md += [f"## {M(sname)}", "", f"> {M(sintro)}", "", "| Term | Definition | Hook |", "|---|---|---|"]
            for term, dfn, hook, (q, right, wrongs, exp) in cards:
                term, dfn, hook, q, right, wrongs, exp = MM((term, dfn, hook, q, right, wrongs, exp))
                assert term not in seen, f"repeated term {term}"; seen.add(term)
                base = term.split(" (")[0].lower()
                if base in dfn.lower(): BAD.append(f"definition repeats its term: {term}")
                check_choices(f"card {term}", right, wrongs)
                cell = lambda s: s.replace("|", "∣")
                md.append(f"| {cell(term)} | {cell(dfn)} | {cell(hook)} |")
                asks[cell(term)] = [{"q": q, "right": right, "wrong": [list(w) for w in wrongs], "exp": exp}]
            md.append("")
    open(os.path.join(root, "cards.md"), "w").write("\n".join(md))
    json.dump(asks, open(os.path.join(root, "asks.json"), "w"), indent=1, ensure_ascii=False)
    guide = dict(U.GUIDE)
    if U.DIR in CHEAT: guide["cheat"] = CHEAT[U.DIR]
    json.dump(MM(guide), open(os.path.join(root, "guide.json"), "w"), indent=1, ensure_ascii=False)
    json.dump([], open(os.path.join(root, "scenarios.json"), "w"))
    open(os.path.join(root, "watch.md"), "w").write(M(U.WATCH))
    tips = ["Read every choice before you pick: the test asks for the BEST-supported answer, not just one that is true.",
            "After you answer, read the explanation even if you were right."]
    secs = []
    for n, (name, items) in enumerate(getattr(U, "SETS", []), 1):
        secs.append({"name": name, "mode": "practice", "tips": tips, "questions": mcqs(items, f"{U.KEY}{n}-", 700 + n)})
    if getattr(U, "WORK", None):
        qs = []
        for qid, title, stem, parts in U.WORK:
            qs.append(MM({"id": qid, "type": "frq", "topic": title, "title": title, "stem": stem, "data": [],
                          "parts": [dict({"k": k, "prompt": p, "model": m}, **({"accept": a} if a else {})) for k, p, m, a in parts]}))
        secs.append({"name": "Show your work", "mode": "practice",
                     "tips": ["Write every step on paper, as you would on the test, then open the worked solution and mark yourself.",
                              "Parts with a single number or short answer check themselves when you type it."], "questions": qs})
    if getattr(U, "MOCK", None):
        secs.append({"name": "Unit test practice", "mode": "exam", "exam": "Mock test",
                     "examTips": ["Treat this like the real test: Timer on, no notes, paper and a calculator.", "Then use Retest Missed Questions."],
                     "tips": tips, "questions": mcqs(U.MOCK, f"{U.KEY}M-", 790)})
    if getattr(U, "SAQ", None):
        secs.append(saq_section(U.SAQ))
    json.dump({"sections": secs}, open(os.path.join(root, "practice.json"), "w"), indent=1, ensure_ascii=False)
    if getattr(U, "TOPICDECK", None):
        g = json.load(open(os.path.join(root, "guide.json"))); g["topicDeck"] = U.TOPICDECK
        json.dump(g, open(os.path.join(root, "guide.json"), "w"), indent=1, ensure_ascii=False)
    if getattr(U, "BANK", None):
        json.dump({"sections": [{"name": "Midterm bank", "mode": "bank", "tips": [], "questions": mcqs(U.BANK, f"{U.KEY}B-", 900, True)}]},
                  open(os.path.join(root, "bank.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{U.DIR}: {len(seen)} cards, " + ", ".join(f"{s['name']} {len(s['questions'])}" for s in secs) + f", bank {len(getattr(U, 'BANK', []))}")


SAQ_NAME = "Midterm short answers"


def kwnorm(t):
    """Same normalizing as the engine's key-word checker (js/91-kwcheck.js): whole words, case and punctuation ignored."""
    t = t.lower().replace("’", "'").replace("‘", "'")
    t = re.sub(r"[^a-z0-9'%.+ -]+", " ", t)
    return " " + re.sub(r"\s+", " ", t).strip() + " "


def saq_section(items):
    """items: [(id, topic, lead, [(k, prompt, model, earns, [[words], ...], [labels])])]. Every model must pass its own checklist."""
    qs = []
    for qid, topic, lead, parts in items:
        ps = []
        for k, prompt, model, earns, check, labels in parts:
            low = kwnorm(model)
            for g in check:
                if not any(re.search(r"(^|[^a-z0-9.])" + re.escape(kwnorm(w).strip()) + r"($|[^a-z0-9])", low.replace(". ", "  ")) for w in g): BAD.append(f"{qid}{k}: model misses {g}")
            assert len(check) == len(labels)
            ps.append({"k": k, "prompt": prompt, "model": model, "earns": earns, "check": check, "checkLabels": labels})
        qs.append({"id": qid, "type": "saq", "topic": topic, "lead": lead, "parts": ps})
    return {"name": SAQ_NAME, "mode": "practice",
            "tips": ["These are written like the hard short answers on the midterm: answer every part in 2 to 4 sentences with specific evidence.",
                     "Then check against the model and the checklist, and mark each part yourself (or grade with Gemini)."], "questions": qs}


def add_saq(dirname, items):
    """Puts the short answers into a hand-written unit's practice.json, replacing an older copy."""
    p = os.path.join(ROOT, dirname, "practice.json")
    d = json.load(open(p))
    d["sections"] = [s for s in d["sections"] if s["name"] != SAQ_NAME] + [saq_section(items)]
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
    print(f"{dirname}: {len(items)} short answers")


MISSED_NAME = "You missed this before"


def add_review(dirname):
    """Hand-written Unit 1: puts in the rebuilt cheat sheet and, first in Practice, the "You missed this before" set."""
    g = os.path.join(ROOT, dirname, "guide.json")
    d = json.load(open(g)); d["cheat"] = CHEAT[dirname]
    json.dump(d, open(g, "w"), indent=1, ensure_ascii=False)
    p = os.path.join(ROOT, dirname, "practice.json")
    d = json.load(open(p))
    sec = {"name": MISSED_NAME, "mode": "practice", "tips": [MISSED_NOTE, "On a two-text question, cover the choices and say what BOTH texts share before you look."],
           "questions": mcqs(MISSED, "Y", 707)}
    d["sections"] = [sec] + [s for s in d["sections"] if s["name"] != MISSED_NAME]
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
    print(f"{dirname}: cheat sheet, {len(MISSED)} missed-before questions")


if __name__ == "__main__":
    import saq_u1
    add_saq(saq_u1.DIR, saq_u1.SAQ)
    add_review(saq_u1.DIR)
    for m in (sys.argv[1:] or ["u2"]):
        build(m)
    if BAD:
        print("\n".join(BAD)); sys.exit(1)
