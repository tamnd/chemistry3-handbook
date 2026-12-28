"""P5, Chapter 14, fig:unk-check-traps. Four spectra, each with one trap."""

import math

from _p5_14 import CO_B0, CO_B1, FULL, Frame, base, figure, page, record, say, says, seen, side, straight, tint, GREY, pen

H = 3.3
TEETH = straight(2143.27, CO_B0, CO_B1, top=30)


@figure("p5-14-check-four-traps", size=(FULL, H), kind="graph",
        alt="Four fields. P: a strip from 3700 to 3900 full of lines without order. Q: a smooth wide valley from 1000 to 3000 without teeth. R: a curve from 2100 to 2190 that is flat at zero but for one peak in the middle. S: a list with the names methane 0.42, hydrogen bromide 0.01, acetylene 0.00 and the word best before methane.")
def draw(c):
    page(c, FULL, H)
    at = ((1.1, 5.1), (7.9, 5.1), (1.1, 1.0), (7.9, 1.0))
    for (x, y), name in zip(at, "PQRS"):
        say(c, x - 1.0, y + 1.4, name, size="normalsize")
    f = Frame(c, (3700, 3900), (-100, 5), (1.1, 5.1, 6.1, 7.9))

    pen(c, sorted(t for t in record("h2o", "1") if 3700 <= t[0] <= 3900), lambda v: f(v, 0)[0], 5.2, 7.7, width=0.3)
    base(c, f, "", (3700, 3800, 3900))
    f = Frame(c, (1000, 3000), (0, 105), (7.9, 5.1, 12.9, 7.9))
    c.path([f(1000 + 20 * i, 90 - 45 * math.exp(-((i * 20 - 950) / 520) ** 2)) for i in range(101)], width=1.2)
    base(c, f, "", (1000, 2000, 3000))
    side(c, f, "", (0, 100), over=0.2)
    f = Frame(c, (2100, 2190), (0, 105), (1.1, 1.0, 6.1, 3.8))
    c.path([f(2100 + 0.3 * i, 100 * 10 ** -(9 * seen(TEETH, 2100 + 0.3 * i, 2.4))) for i in range(301)], width=0.8)
    base(c, f, "", (2100, 2140, 2180))
    side(c, f, "", (0, 100), over=0.2)
    c.rounded_rect(7.7, 0.9, 13.1, 3.8, 0.1, color=GREY, width=0.8, fill=tint(GREY, 0.94))
    for k, (a, b) in enumerate((("best match:", ""), ("methane", "0.42"), ("hydrogen bromide", "0.01"), ("acetylene", "0.00"))):
        say(c, 8.0, 3.4 - 0.65 * k, a, color="mutedtext" if not k else "ink")
        say(c, 12.8, 3.4 - 0.65 * k, b, pos="left") if b else None
    say(c, 0.1, 0.15, "light in \\% against cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.15, "measured, P; the others are calculated")
