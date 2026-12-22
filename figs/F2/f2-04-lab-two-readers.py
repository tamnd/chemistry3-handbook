"""F2, Chapter 4, fig:wei-lab-readers. The errors of two simulated readers of the twelve scales, in tenths of a division."""

from statistics import mean, stdev

from _f2_04 import PUSH, WATER
from _f2_04_scales import ONE, TWELVE, TWO

from chb.figlib import FULL, figure

KIND = [kind for _, kind, *_ in TWELVE]


def part(errors, burette):
    return [e for e, k in zip(errors, KIND, strict=True) if (k == "burette") == burette]


@figure("f2-04-lab-two-readers", size=(FULL, 2.2), kind="graph", aspect="auto",
        alt="Two rows of twelve marks over a line from minus 5 to 5 tenths of a division. Upper row: all marks lie around zero. Lower row: the dots of the "
            "cylinders lie around plus 2, and the rings of the burettes around minus 2.")
def two_readers(c):
    c.number_line(-5, 5, 1, every=1, arrows="", over=0.3)
    c.path([(0, 0), (0, 4.1)], color="muted", width=0.7, dash="dashed")
    for y, words, errors in ((2.9, "first reader", ONE), (1.2, "second reader", TWO)):
        c.segment((-5, y - 0.3), (5, y - 0.3), color="light", width=0.6)
        for burette, colour in ((False, WATER), (True, PUSH)):
            v = part(errors, burette)
            done = []
            for e in sorted(v):
                k = sum(abs(e - o) < 0.17 for o in done)
                done.append(e)
                p = (e, y + (0.55 if burette else 0) + 0.24 * k)
                c.point(p, color=colour, r=3.2)
                if burette:
                    c.point(p, color="white", r=2.0)
            c.polygon([(mean(v), y - 0.32), (mean(v) - 0.09, y - 0.62), (mean(v) + 0.09, y - 0.62)], fill=colour, color=colour, width=0.3)
        c.text((-5.2, y), words, pos="left", gap=3)
    c.text((5.35, 0), "tenths", pos="right", gap=3)


if __name__ == "__main__":
    for r in (ONE, TWO):
        for b in (False, True):
            v = part(r, b)
            print(b, [round(x, 1) for x in v], round(mean(v), 2), round(stdev(v), 2))
