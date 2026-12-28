"""Q2, Chapter 11, fig:chg-opening. One atom, one cloud, five rules, five numbers."""

from _q2_11 import FLAT, FULL, GREY, RULES, RULE_HUE, RULE_NAME, arrow, atoms, look, np, oxygen, page, rect, sticks, true_minus, words

from chb.figlib import figure


@figure("q2-11-opening-five-answers", size=(FULL, 1.95), kind="graph",
        alt="Left the molecule water with an arrow to its oxygen atom. Right five bars with the names of five rules, Mulliken, Löwdin, intrinsic, Hirshfeld and "
            "field, each with another negative charge.")
def fig(c):
    page(c, FULL, 1.95)
    spot = sticks(c, "water", (2.1, 3.1), 1.5, look(0, 0, FLAT), np.array([0, 0, 0.3]), r=0.42, names=True, width=2.6)
    o = next(p for p, (s, _) in zip(spot, atoms("water")) if s == "O")
    words(c, 2.1, 0.55, "How much charge is here?")
    arrow(c, (2.1, 0.85), (o[0], o[1] - 0.55), width=1.2)
    q = {r: oxygen("water", r) for r in RULES}
    far = max(abs(v) for v in q.values())
    for i, r in enumerate(RULES):
        y = 4.2 - 0.78 * i
        words(c, 6.6, y, RULE_NAME[r], pos="left")
        rect(c, 6.75, y - 0.22, 6.75 + 5.0 * abs(q[r]) / far, y + 0.22, color=RULE_HUE[r], fill=RULE_HUE[r], k=0.7, width=0.9)
        words(c, 6.9 + 5.0 * abs(q[r]) / far, y, true_minus(q[r]) + r" $e$", pos="right", gap=0)
    c.segment((6.75, 0.7), (6.75, 4.6), color=GREY, width=0.7)
