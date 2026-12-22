"""F2, Chapter 14, fig:emg-mouths. A sketch: reports in a month in two departments that are made up."""

from _f2_14 import BAD, GOOD, STEEL, tint, words

from chb.figlib import FULL, figure

BLAME = [3, 2, 3, 3, 1, 1, 0, 0, 1, 0, 0, 0]
THANK = [2, 3, 2, 3, 4, 4, 6, 5, 7, 6, 7, 8]
assert len(BLAME) == len(THANK) == 12


@figure("f2-14-blame-closes-mouths", size=(FULL, 2.0), kind="graph",
        alt="A sketch with two graphs of bars for twelve months. Both departments begin with two or three reports in a month. After month 4 the first one says How stupid of you, and its bars fall to zero. The second one says Thank you, the shelf is empty on Friday, and its bars grow to eight.")
def mouths(c):
    c.view(0, 13.4, 0, 5.06)
    for x0, data, colour, name, said in ((0.75, BLAME, BAD, "Department 1", "``How stupid of you!''"), (7.55, THANK, GOOD, "Department 2", "``Thank you. The shelf is empty.''")):
        base, w, u = 0.85, 0.44, 0.36
        c.path([(x0, base + 3.3), (x0, base), (x0 + 12 * w + 0.25, base)], width=1.0)
        for k in (0, 4, 8):
            c.segment((x0 - 0.08, base + k * u), (x0, base + k * u), width=0.8)
            words(c, x0 - 0.17, base + k * u, str(k), pos="left", size="scriptsize")
        for i, n in enumerate(data):
            a = x0 + 0.12 + i * w
            if n:
                c.polygon([(a, base), (a + w - 0.12, base), (a + w - 0.12, base + n * u), (a, base + n * u)], fill=tint(colour, 0.35 if i > 3 else 0.65), color=None)
            words(c, a + (w - 0.12) / 2, base - 0.25, str(i + 1), size="scriptsize", color=STEEL)
        line = x0 + 0.06 + 4 * w
        c.path([(line, base), (line, base + 3.3)], color=colour, width=1.2, dash="dashed")
        words(c, x0 + 0.15, base + 3.75, r"\textbf{" + name + "}", color=colour, pos="right")
        words(c, line + 0.12, base + 3.2, said, color=colour, pos="right")
        words(c, x0 + 6 * w, 0.2, "month (the bars are reports in a month)", color=STEEL)
