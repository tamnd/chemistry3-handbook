"""S15, Chapter 7, fig:run-two-tables-of-food. Four slices of cheese with eleven and with six slices of bread."""

from _s15 import MARK, STRUT, page, runs_out
from _s15_07 import bread, cheese, run, sandwich

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s15-07-two-tables-of-food", size=(FULL, 2.75), kind="drawing",
        alt="Two tables. Left: eleven slices of bread and four of cheese. The cheese has a dashed border. Four sandwiches are made and three slices of bread are left. "
            "Right: six slices of bread and four of cheese. The bread has a dashed border. Three sandwiches are made and one slice of cheese is left.")
def f(c):
    page(c, FULL, 2.75)
    for x, n in ((0.2, 11), (6.95, 6)):
        first, made, left, _ = run({"bread": 2, "cheese": 1}, {"sandwich": 1}, {"bread": n, "cheese": 4})
        c.rounded_rect(x, 0.15, x + 6.3, 6.8, 0.15, color="muted", width=0.8)
        for k in range(n):
            bread(c, x + 0.6 + 0.72 * (k % 5), 6.15 - 0.82 * (k // 5), 0.66)
        for k in range(4):
            cheese(c, x + 4.75 + 0.85 * (k % 2), 6.0 - 0.95 * (k // 2), 0.75)
        if first == "cheese":
            runs_out(c, x + 4.25, 4.45, x + 6.1, 6.55)
            assert (made["sandwich"], left["bread"]) == (4, 3)
        else:
            runs_out(c, x + 0.15, 4.85, x + 3.95, 6.65)
            assert (made["sandwich"], left["cheese"]) == (3, 1)
        c.arrow((x + 3.15, 3.95), (x + 3.15, 3.15), color=MARK, width=1.4)
        c.text((x + 3.35, 3.55), STRUT + f"the {first} runs out", pos="right", color=MARK)
        for k in range(int(made["sandwich"])):
            sandwich(c, x + 0.75 + 1.2 * (k % 2) + 0.05, 2.6 - 0.75 * (k // 2), 0.78)
        if first == "cheese":
            for k in range(3):
                bread(c, x + 3.75 + 0.9 * k, 2.2, 0.8)
        else:
            cheese(c, x + 4.65, 2.2, 0.9)
        c.text((x + 1.4, 0.95), STRUT + f"{made['sandwich']:.0f} sandwiches")
        c.text((x + 4.65, 0.95), STRUT + ("3 slices left over" if first == "cheese" else "1 slice left over"))
