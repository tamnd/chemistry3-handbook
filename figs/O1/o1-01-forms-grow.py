"""O1, Chapter 1, fig:car-forms-grow. The number of alkanes with 1 to 40 carbons, and the mass of one milligram of each."""

from math import log10

from _o1_01 import CENTRE, OUT, STRUT, alkanes, page

from chb.figlib import FULL, figure

MANY = [alkanes(n) for n in range(1, 41)]
assert MANY[9] == 75 and MANY[19] == 366319 and MANY[29] == 4111846763 and MANY[39] == 62481801147341
MASS = {0: "1 mg", 2: "0.1 g", 4: "10 g", 6: "1 kg", 8: "100 kg", 10: "10 t", 12: "1000 t", 14: "100,000 t"}      # 10**k mg


@figure("o1-01-forms-grow", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Points for the number of alkanes against the number of carbon atoms, from 1 to 40. Each line of the scale is a hundred times the one below, from "
            "1 to 10 to the power 14. After the first ten the points lie nearly on a straight line. Marked are 75 for ten carbons, "
            "366,319 for twenty, 4.1 billion for thirty and 62 million million for forty. The scale on the right has the mass of one milligram of each, "
            "from 1 mg to 100,000 tonnes.")
def forms_grow(c):
    page(c, FULL, 3.0)
    x0, y0, dx, dy = 1.45, 1.0, 0.245, 0.43
    x1 = x0 + 41.5 * dx
    for k in range(0, 15, 2):
        c.segment((x0, y0 + k * dy), (x1, y0 + k * dy), color="light" if k else "ink", width=0.8)
        c.label((x0 - 0.12, y0 + k * dy), "1" if k == 0 else "100" if k == 2 else f"10^{{{k}}}", pos="left", gap=0, tick=True)
        c.text((x1 + 0.12, y0 + k * dy), STRUT + MASS[k], pos="right", gap=0, color=OUT)
    for n, m in enumerate(MANY, 1):
        big = n % 10 == 0
        c.circle((x0 + n * dx, y0 + dy * log10(m)), 0.115 if big else 0.07, n=26, fill=CENTRE if big else "#5B8F8F", color="white", width=0.5)
        if big or n == 1:
            c.label((x0 + n * dx, 0.72), str(n), pos="center", tick=True)
    for n, words, dxx, dyy, pos in ((10, "75", 0.15, -0.3, "right"), (20, "366,319", 0.2, -0.3, "right"), (30, r"$4.1 \times 10^{9}$", 0.2, -0.3, "right"),
                                    (40, r"$6.2 \times 10^{13}$", -0.75, -0.2, "left")):
        c.text((x0 + n * dx + dxx, y0 + dy * log10(MANY[n - 1]) + dyy), words, pos=pos, gap=0, color=CENTRE)
    c.text((x0 + 20 * dx, 0.26), STRUT + "carbon atoms", color="mutedtext")
    c.text((0.1, 7.38), STRUT + "how many alkanes", pos="right", gap=0, color="mutedtext")
    c.text((13.36, 7.38), STRUT + "1 mg of each weighs", pos="left", gap=0, color=OUT)
