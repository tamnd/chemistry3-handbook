"""F3, Chapter 10, fig:odd-rule-before. The same six titrations in two notebooks, with and without a rule."""

from _f3_10 import FAR, mean, near, stdev

from chb.figlib import FULL, figure

RUNS = (("24.15", False), ("24.20", False), ("24.60", True), ("24.10", False), ("24.15", True), ("24.35", False))
VALUES = [float(v) for v, _ in RUNS]
RULE = [v for v, (_, b) in zip(VALUES, RUNS, strict=True) if not b]
TASTE = [v for v in VALUES if v != 24.60]
assert near(mean(RULE), 24.20, 2) and near(mean(TASTE), 24.19, 2) and near(stdev(RULE), 0.11, 2) and near(stdev(TASTE), 0.10, 2)


@figure("f3-10-rule-before", size=(FULL, 3.0), panels=2, cols=2, kind="drawing",
        alt="Two pages with the same six volumes: 24.15, 24.20, 24.60, 24.10, 24.15 and 24.35 millilitres. Runs 3 and 5 had a bubble. "
            "On the left page the rule stands at the top: a run with a bubble does not count. Runs 3 and 5 are struck out. On the "
            "right page there is no rule. Only run 3, with 24.60, is struck out.")
def rule_before(cs):
    for c, rule in zip(cs, (True, False), strict=True):
        c.caption = "the rule stands first" if rule else "the number decides"
        c.polygon([(0, 0), (4.2, 0), (4.2, 4.3), (0, 4.3)], fill="#FBF9F3", color="muted", width=0.8)
        if rule:
            c.text((0.25, 4.0), "Rule: a run with a bubble", pos="right", gap=0)
            c.text((0.25, 3.62), "does not count.", pos="right", gap=0)
        c.segment((0.2, 3.35), (4.0, 3.35), width=0.6)
        for k, (v, bubble) in enumerate(RUNS):
            y = 3.02 - 0.5 * k
            out = bubble if rule else v == "24.60"
            c.text((0.3, y), str(k + 1), pos="right", color="muted", gap=0)
            c.text((0.8, y), f"{v} mL", pos="right", gap=0)
            if bubble:
                c.text((2.35, y), "bubble", pos="right", gap=0)
            if out:
                c.segment((0.72, y), (2.05, y), color=FAR, width=1.1)
                c.text((3.4, y), "out", pos="right", color=FAR, gap=0)
