"""A2, Chapter 3, fig:twp-toss. Four steps of one run: 10, 100, 1000 and 10,000 molecules with two chlorine atoms, drawn by chance."""

from _a2_03 import CL, FULL, MASS, STRUT, Sheet, draws, figure, page, ring, shares


@figure("a2-03-toss-and-stack", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Four small bar charts for 10, 100, 1000 and 10,000 molecules drawn by chance. Each has three bars for no, one "
            "and two heavy atoms, and rings at 57.4, 36.7 and 5.9 percent. The bars of the first chart miss the rings, and in "
            "the last chart they reach them.")
def toss_and_stack(c):
    page(c, FULL, 2.3)
    goal = [100 * p for p in shares(CL, CL)]
    for k, count in enumerate((10, 100, 1000, 10000)):
        x0 = 0.95 + 3.2 * k
        seen = draws(1, count)
        s = Sheet(c, (x0, x0 + 2.75, 1.35, 4.95), -0.7, 2.7, "mass", (0, 1, 2), "", MASS, mark=False)
        for h in (0, 50, 100):
            c.tick((x0, s.y(h / 80)), (1, 0), length=4) if h < 80 else None
            if k == 0 and h < 80:
                c.text((x0 - 0.14, s.y(h / 80)), STRUT + str(h), pos="left", gap=0, color="mutedtext")
        c.segment((x0, 1.35), (x0, 4.95), color="ink", width=0.6)
        for j in range(3):
            s.bar(j, 100 * seen[j] / count / 80, width=11)
            ring(c, s, j, goal[j] / 0.8)
        c.text((x0 + 1.4, 5.4), STRUT + f"{count:,}".replace(",", "{,}" if count > 9999 else ""))
    c.text((0.05, 5.4), STRUT + r"\%", pos="right", gap=0)
    c.text((6.9, 0.35), STRUT + "number of heavy atoms in the molecule")
