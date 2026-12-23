"""A1, Chapter 2, fig:sep-chain. One hundred particles go through four steps of 95 percent."""

from _a1_02 import ANALYTE, STRUT, W, WRONG, box, cross_small, go, page

from chb.figlib import FULL, figure

H = 1.9
LEFT = [round(100 * 0.95 ** n) for n in range(5)]
assert LEFT == [100, 95, 90, 86, 81]


@figure("a1-02-chain-of-shares", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five fields of ten times ten small squares. In the first all hundred are blue. In each following field some more are empty and the newly lost ones have a cross: 95, 90, 86 and 81 "
            "blue squares are left after the steps dry, dissolve, filter and wash.")
def chain(c):
    page(c, FULL, H)
    s = W / 5
    d = 0.185
    for i, n in enumerate(LEFT):
        x0 = (i + 0.5) * s - 5 * d - (0.15 if i else 0)
        for k in range(100):
            x, y = x0 + (k % 10) * d, 1.15 + (k // 10) * d
            if k < n:
                box(c, x + 0.02, y + 0.02, x + d - 0.02, y + d - 0.02, fill=ANALYTE, color=None)
            else:
                box(c, x + 0.02, y + 0.02, x + d - 0.02, y + d - 0.02, fill="white", color="light", width=0.5)
                if i and k < LEFT[i - 1]:
                    cross_small(c, x + d / 2, y + d / 2, 0.06, WRONG)
        c.text((x0 + 5 * d, 0.65), STRUT + f"\\textbf{{{n}}}", color=ANALYTE)
        if i:
            c.text((x0 + 5 * d, 3.55), STRUT + ("dry", "dissolve", "filter", "wash")[i - 1])
            go(c, (x0 - 0.62, 2.05), (x0 - 0.1, 2.05), width=1.2)
        else:
            c.text((x0 + 5 * d, 3.55), STRUT + "in the sample", color="mutedtext")
    c.text((W / 2, 0.15), STRUT + "each step lets 95 of a hundred pass", color="mutedtext")
