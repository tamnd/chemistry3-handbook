"""E3, Chapter 9, fig:nos-pattern. Three invented odorants and the answers of twelve receptors."""

from _e3_09 import FULL, GREY, SMELL, figure, page, panel, tint, words

ANSWERS = {"odorant 1": "210010220102", "odorant 2": "102201022010", "odorant 3": "021122101121"}


@figure("e3-09-pattern-of-receptors", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three rows for three odorants and twelve columns for twelve receptors. Large rings are strong answers, small rings weak ones, "
            "and an empty place is no answer. Each column has at least two answers, and no two rows are the same.")
def pattern(c):
    page(c, FULL, 1.95)
    rows = list(ANSWERS.values())
    assert len(set(rows)) == 3 and all(len(r) == 12 for r in rows) and all(sum(r[k] != "0" for r in rows) >= 2 for k in range(12))
    words(c, 0.2, 4.35, "receptor", "right", "mutedtext")
    for k in range(12):
        words(c, 2.65 + 0.9 * k, 4.35, str(k + 1), color="mutedtext")
    for j, (name, row) in enumerate(ANSWERS.items()):
        y = 3.55 - 1.0 * j
        words(c, 0.2, y, name, "right", SMELL)
        for k, a in enumerate(row):
            x = 2.65 + 0.9 * k
            panel(c, x - 0.4, y - 0.42, x + 0.4, y + 0.42, GREY, 0.95)
            if a != "0":
                c.circle((x, y), 0.3 if a == "2" else 0.14, fill=tint(SMELL, 0.75), color=SMELL, width=1.4)
    c.circle((2.65, 0.45), 0.24, fill=tint(SMELL, 0.75), color=SMELL, width=1.4)
    words(c, 3.05, 0.45, "strong answer", "right")
    c.circle((6.6, 0.45), 0.14, fill=tint(SMELL, 0.75), color=SMELL, width=1.4)
    words(c, 6.9, 0.45, "weak answer", "right")
    words(c, 10.1, 0.45, "empty: no answer", "right")
