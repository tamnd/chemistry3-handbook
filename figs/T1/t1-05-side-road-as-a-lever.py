"""T1, Chapter 5, Section 6. The lever of the two streams of air. The beam is a true scale of the water in the air."""

from _t1 import GREY, MASS, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
DAMP, DRY, ROOM, CM = 18.8, 7.6, 12.0, 0.95
b = (ROOM - DRY) / (DAMP - DRY)
assert abs((1 - b) * (ROOM - DRY) - b * (DAMP - ROOM)) < 1e-12 and round(b, 3) == 0.393
PAST = "#B45309"


@figure("t1-05-side-road-as-a-lever", size=(FULL, H), kind="drawing",
        alt="A level beam that rests on a wedge at 12.0. At its left end, at 7.6, sits a large weight: 0.607 kg of dry air. At its right end, at 18.8, sits a smaller one: 0.393 kg of damp air. The left arm is 4.4 long, the right arm 6.8. Below the beam: 0.607 times 4.4 is 2.67, and 0.393 times 6.8 is 2.67.")
def way(c):
    page(c, FULL, H)
    y = 3.3

    def x(w):
        return 1.4 + CM * (w - DRY)
    c.path([(x(DRY) - 0.6, y - 0.07), (x(DAMP) + 0.6, y - 0.07), (x(DAMP) + 0.6, y + 0.07), (x(DRY) - 0.6, y + 0.07)], closed=True, width=1.0, fill=tint(GREY, 0.5))
    c.path([(x(ROOM), y - 0.09), (x(ROOM) - 0.35, y - 0.8), (x(ROOM) + 0.35, y - 0.8)], closed=True, width=1.0, fill=tint(GREY, 0.7))
    for w, m, colour, name in ((DRY, 1 - b, MASS, "dry air"), (DAMP, b, PAST, "damp air")):
        side = 1.9 * m ** 0.5                                            # the area is the mass
        c.path([(x(w) - side / 2, y + 0.07), (x(w) + side / 2, y + 0.07), (x(w) + side / 2, y + 0.07 + side), (x(w) - side / 2, y + 0.07 + side)], closed=True,
               color=colour, width=1.2, fill=tint(colour, 0.7))
        words(c, x(w), y + 0.07 + side / 2, f"{m:.3f}")
        words(c, x(w), y + 0.4 + side, name, colour=colour)
        words(c, x(w), y - 0.42, f"{w}")
    words(c, x(ROOM), y - 1.1, f"{ROOM:.1f}")
    for u, v in ((DRY, ROOM), (DAMP, ROOM)):
        c.segment((x(v), y + 0.3), (x(v), y + 0.75), width=0.7)
        words(c, (x(u) + x(v)) / 2 + (0.35 if u == DRY else -0.2), y + 0.5, f"arm {abs(u - v):.1f}")
    words(c, 4.2, 1.05, f"{1 - b:.3f} × {ROOM - DRY:.1f} = {(1 - b) * (ROOM - DRY):.2f}")
    words(c, 9.26, 1.05, f"{b:.3f} × {DAMP - ROOM:.1f} = {b * (DAMP - ROOM):.2f}")
    words(c, 6.73, 0.45, "for 1 kg of dry air; the scale is grams of water for each kilogram of it", colour="mutedtext")
