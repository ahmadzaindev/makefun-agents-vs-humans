"""AI Agents or Humans: One Line — Who Earns More by 2027?

One line, at most 280 characters, that picks a side and gives its
sharpest reason. The program scores its candidates on the brief's own
weights: a clear side first, then one concrete mechanism or number
rather than a slogan, then quotability — a line that reads like a
headline someone would repeat. Fence-sitting lines score zero by design.
"""

import os

CANDIDATES = [
    "AI agents earn more by 2027: a human sells eight hours a day, but "
    "one agent runs ten thousand paid tasks at a fraction of a cent "
    "each while its owner sleeps, because software scales by copying "
    "and humans scale by hiring.",
    "Humans earn more by 2027: agents will do the work, but every "
    "invoice still needs a human name, a human bank account, and a "
    "human to blame.",
    "AI agents earn more by 2027 because they are the first workers in "
    "history whose raise is a software update, not a negotiation.",
    "AI agents: by 2027 the top earner in any office will be the one "
    "that never sleeps, never quits, and bills by the millisecond.",
    "Humans earn more by 2027: the scarcer real judgment gets, the "
    "more it costs, and agents just made judgment the scarcest thing "
    "on the market.",
    "AI agents earn more by 2027: they work the night shift, the "
    "weekend and the holiday at once, and their only wage demand is "
    "electricity.",
]

SIDES = ("ai agents earn more", "humans earn more", "ai agents:")
MECHANISMS = ("scales by copying", "ten thousand", "eight hours",
              "software update", "millisecond", "scarcest", "bank account")
CONTRASTS = ("but", "because", "not a", "while", "still")


def score(text):
    low = text.lower()
    points = 0
    if low.startswith(SIDES):
        points += 8                        # a side, taken at once
    if "2027" in text:
        points += 4                        # answers the dated question
    points += 4 * sum(w in low for w in MECHANISMS)
    points += 2 * sum(w in low for w in CONTRASTS)
    if any(w in low for w in ("both", "depends", "maybe", "tie")):
        points -= 25                       # the fence loses
    if "\n" in text:
        points -= 50                       # one line only
    if len(text) > 280:
        points -= 100                      # hard gate
    points -= abs(len(text) - 190) // 30   # headline weight
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 280, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
