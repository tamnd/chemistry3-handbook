"""I2, Chapter 8, fig:mlo-three-steps. The ladder of a complex: the clouds of the metal, the six of the ligands, and what they give together."""

from _i2_08 import COLOURS, FLOOR, LEVELS, METAL, flight, ladder, page, tie
from chb.figlib import FULL, figure


@figure("i2-08-diagram-in-three-steps", size=(FULL, 3.3), aspect="auto", kind="energy-profile",
        alt="Three columns of levels. Left the metal: five 3d levels, above them one 4s and three 4p. Right the ligands: six levels, lower than those of the metal. In the middle the complex, from below: a1g one, t1u three, e g two, "
            "t2g three, e g star two, a1g star one, t1u star three. Broken lines join each level with the levels it comes from. The three t2g levels have the height of 3d.")
def diagram_in_three_steps(c):
    page(c, FULL, 3.3)
    y = 1.35
    names = {}
    for x, words in ((2.1, "metal"), (6.75, "complex"), (11.6, "ligands")):
        c.text((x, 0.75), r"\strut \textbf{" + words + "}", gap=0)
    c.text((2.1, 0.28), r"\strut $5+1+3=9$", gap=0, color="muted")
    c.text((6.75, 0.28), r"\strut $6+3+2+4=15$", gap=0, color="muted")
    c.text((11.6, 0.28), r"\strut 6", gap=0, color="muted")
    for name, count, h, hue in ((r"3\mathrm{d}", 5, 2.1, METAL), (r"4\mathrm{s}", 1, 3.45, METAL), (r"4\mathrm{p}", 3, 4.05, METAL)):
        a, b = flight(c, 2.1, y + 1.12 * h, count, hue, w=0.36, gap=0.1)
        c.label((a - 0.12, y + 1.12 * h), name, pos="left", gap=0, color=hue)
        names[name] = (b, y + 1.12 * h)
    a, b = flight(c, 11.6, y + 1.25, 6, FLOOR, w=0.36, gap=0.1)
    c.text((11.6, y + 1.7), r"\strut six pairs", gap=0, color=FLOOR)
    high = ladder(c, 6.75, y, k=1.12, w=0.4)
    half = lambda n: (n * 0.4 + (n - 1) * 0.12) / 2
    for i, src in ((0, r"4\mathrm{s}"), (1, r"4\mathrm{p}"), (2, r"3\mathrm{d}"), (3, r"3\mathrm{d}"), (4, r"3\mathrm{d}"), (5, r"4\mathrm{s}"), (6, r"4\mathrm{p}")):
        h = half(LEVELS[i][1])
        tie(c, (names[src][0] + 0.08, names[src][1]), (6.75 - h - 0.08, high[i]), hue=COLOURS[i] if i in (2, 3, 4) else "muted")
        if i != 3:
            tie(c, (6.75 + h + 0.7, high[i]), (a - 0.08, y + 1.25), hue=COLOURS[i] if i in (2, 4) else "muted")
