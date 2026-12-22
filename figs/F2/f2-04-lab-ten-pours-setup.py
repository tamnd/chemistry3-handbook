"""F2, Chapter 4, fig:wei-lab-pours-setup. The home lab: a jug read with a level eye, and a syringe that empties into the cup on the scale."""

from _f2_04 import PUSH, STEEL, WATER, jug, scale, tint
from _f2_04_glass import eye

from chb.figlib import FULL, figure


def syringe(c, x, y, volume):
    """A syringe of 10 mL that points down, with its tip at (x, y) and its plunger at `volume`. Lengths in cm."""
    r, one = 0.75, 0.566                                   # the barrel, and 1 mL in it
    foot = y + 0.8

    def v(u):
        return foot + u * one
    c.polygon([(x - 0.18, y), (x + 0.18, y), (x + 0.18, foot), (x - 0.18, foot)], fill=tint(WATER, 0.62), width=0.8)
    c.polygon([(x - r, foot), (x + r, foot), (x + r, v(volume)), (x - r, v(volume))], color=None, fill=tint(WATER, 0.62))
    c.polygon([(x - r, v(volume)), (x + r, v(volume)), (x + r, v(volume) + 0.5), (x - r, v(volume) + 0.5)], fill="#33383D", width=0.5)
    c.polygon([(x - 0.2, v(volume) + 0.5), (x + 0.2, v(volume) + 0.5), (x + 0.2, v(volume) + 7.0), (x - 0.2, v(volume) + 7.0)], fill=tint(STEEL, 0.75),
              width=0.7)
    c.segment((x - 0.8, v(volume) + 7.0), (x + 0.8, v(volume) + 7.0), width=2.2, color=STEEL)
    c.path([(x - 1.25, v(11.5)), (x - r, v(11.5)), (x - r, foot), (x + r, foot), (x + r, v(11.5)), (x + 1.25, v(11.5))], width=1.0)
    for i in range(11):
        c.segment((x + r, v(i)), (x + r - (0.6 if i % 5 == 0 else 0.35), v(i)), width=0.7, color="ink" if not v(volume) < v(i) < v(volume) + 0.5 else "white")


@figure("f2-04-lab-ten-pours-setup", size=(FULL, 3.2), kind="apparatus",
        alt="Two pictures on one table. Left: a measuring jug with water at its lowest line stands in front of a card, white above and black below. An eye looks at the "
            "line along a level dashed line. Right: a syringe points down into a plastic cup on a scale. The scale shows 35.24 grams, and the note says that this is the fourth stroke.")
def setup(c):
    c.view(-14.5, 19.5, -1.7, 17.0)
    c.segment((-14.5, 0), (19.5, 0), color="muted", width=0.9)
    # the jug and its card
    c.polygon([(-3.4, 0.05), (6.4, 0.05), (6.4, 9.6), (-3.4, 9.6)], fill="white", width=0.8)
    h, w = 8.0, 6.2
    z = 0.3
    line = 0.05 + z * h
    c.polygon([(-3.4, 0.05), (6.4, 0.05), (6.4, line - 0.25), (-3.4, line - 0.25)], fill="#33383D", width=0.5)
    b, t = 0.42 * w, 0.5 * w
    x = 0.6
    c.polygon([(x - b, 0.05), (x + b, 0.05), (x + b + (t - b) * 0.05, line), (x - b - (t - b) * 0.05, line)], fill=tint(WATER, 0.5), color=None)
    jug(c, x, 0.05, w=w, h=h, level=z, marks=0)
    for k, words in ((0.3, "100"), (0.52, "200"), (0.74, "300")):
        c.segment((x - 0.9, 0.05 + k * h), (x + 0.5, 0.05 + k * h), width=0.9)
        c.text((x + 0.5, 0.05 + k * h), words, pos="right", gap=2)
    eye(c, (-12.4, line), 0, 1.0)
    c.segment((-11.2, line), (x - 0.9, line), color=PUSH, width=1.0, dash="dashed")
    c.text((-8.2, line), "level", pos="above", color=PUSH, gap=3)
    c.text((-3.0, 8.9), "card", pos="right", gap=0)
    c.text((-2.5, -0.95), "ten pours from the jug", pos="center")
    # the scale, the cup and the syringe
    top = scale(c, 14.0, 0.05, "35.24 g", w=9.0, h=2.0)
    c.polygon([(12.05, top), (15.95, top), (16.1, top + 1.3), (11.9, top + 1.3)], fill=tint(WATER, 0.62), color=None)
    c.path([(11.4, top + 5.0), (12.05, top), (15.95, top), (16.6, top + 5.0)], width=1.0)
    syringe(c, 14.0, top + 3.4, 4.5)
    c.text((16.2, 13.2), "stroke 4", pos="right", gap=2)
    c.text((14.0, -0.95), "five runs of ten strokes", pos="center")
