"""F6, Chapter 9, fig:crd-check-triad. Three sets of three with the weights of 1869, each on a line from the lightest to the heaviest."""

from _f6_09 import FULL, GREY, SOURCE, M, WEIGHT, dot, figure, page, say

SETS = (("S", "Se", "Te"), ("Al", "Fe", "Rb"), ("Mg", "Zn", "Cd"))
A, B = 2.4, 11.0


@figure("f6-09-check-triad", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Three lines with the lightest element at the left, the heaviest at the right, a square at their mean and a blue dot for the element between. S 32, Se 79.4, Te 128, mean 80. "
            "Al 27.4, Fe 56, Rb 85.4, mean 56.4. Mg 24, Zn 65.2, Cd 112, mean 68.")
def check(c):
    page(c, FULL, 1.75)
    for k, (a, m, b) in enumerate(SETS):
        y = 3.75 - 1.5 * k
        c.segment((A, y), (B, y), color=GREY, width=1.2)
        for x, s, side in ((A, a, "left"), (B, b, "right")):
            c.segment((x, y - 0.13), (x, y + 0.13), color=GREY, width=1.2)
            say(c, x + (-0.15 if side == "left" else 0.15), y, f"{s} {WEIGHT[s]}", pos=side, size="small")
        dot(c, (A + B) / 2, y, "computed", r=0.1)
        x = A + (B - A) * (M[m] - M[a]) / (M[b] - M[a])
        dot(c, x, y, "source", r=0.1)
        say(c, x - 0.05, y + 0.36, f"{m} {WEIGHT[m]}", color=SOURCE, pos="left")
        say(c, (A + B) / 2 + 0.05, y + 0.36, f"mean {(M[a] + M[b]) / 2:.4g}", pos="right")
