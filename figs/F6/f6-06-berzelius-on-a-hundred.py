"""F6, Chapter 6, fig:atw-berzelius. Ten weights of 1814 with oxygen as 100, the same with oxygen as 16, and their ratio to ours."""

from _f6_06 import B1814, FULL, GREY, INK, NOW, SOURCE, TODAY, WOOD, dot, figure, grid, page, rows, say, tint


TEN = ("carbon", "sulfur", "platinum", "copper", "iron", "zinc", "lead", "mercury", "silver", "potassium")
RATIO = {k: 0.16 * B1814[k] / NOW[k] for k in TEN}
assert [round(RATIO[k]) for k in TEN] == [1, 1, 1, 2, 2, 2, 2, 2, 4, 4] and all(abs(RATIO[k] / round(RATIO[k]) - 1) < 0.035 for k in TEN)


@figure("f6-06-berzelius-on-a-hundred", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A table with ten elements. Number of 1814, times 0.16, divided by ours: "
            + "; ".join(f"{k} {B1814[k]:g}, {0.16 * B1814[k]:.1f}, {RATIO[k]:.2f}" for k in TEN)
            + ". Beside it the ten ratios as dots on a scale from 0 to 5: three stand at 1, five at 2 and two at 4.")
def berzelius_on_a_hundred(c):
    page(c, FULL, 2.75)
    ys = rows(6.9, 0.5, 11)
    body = [[k, ({"potassium": "978.0", "sulfur": "201.00"}.get(k, f"{B1814[k]:g}"), SOURCE), f"{0.16 * B1814[k]:.1f}", rf"\textbf{{{RATIO[k]:.2f}}}"] for k in TEN]
    grid(c, (0.05, 2.05, 4.15, 6.0, 7.75), ys, body, head=["element", "O = 100", "times 0.16", "by ours"])
    X = lambda r: 8.2 + 1.0 * r
    for r in range(6):
        c.segment((X(r), ys[-1]), (X(r), ys[1]), color=tint(TODAY, 0.35) if r in (1, 2, 4) else tint(GREY, 0.75), width=1.2 if r in (1, 2, 4) else 0.6)
        say(c, X(r), 1.05, str(r), color=INK if r in (1, 2, 4) else GREY)
    for k, name in enumerate(TEN):
        dot(c, X(RATIO[name]), (ys[k + 1] + ys[k + 2]) / 2, r=0.11)
    say(c, X(2.5), 0.45, "his weight divided by ours", color=GREY)
    say(c, X(2.5), 6.65, "whole numbers, no cloud", color=WOOD)
