"""F2, Chapter 6, fig:bat-clamp-anatomy. A clamp from above, with its four parts named, and the neck of a flask between the jaws."""

from _f2_06 import HOT, STEEL, good, tint

from chb.figlib import FULL, figure

CORK = "#C49A6C"


@figure("f2-06-clamp-anatomy", size=(FULL, 2.2), kind="drawing",
        alt="A clamp from above. On the left the rod of the stand, a round spot, sits in a block with a screw, the boss. A straight arm goes from the boss to the right and "
            "ends in two jaws lined with cork. Between the jaws is the ring of the glass neck. A second screw closes the jaws.")
def clamp(c):
    c.view(-4, 22, -5.4, 5.4)
    c.rounded_rect(-1.5, -1.5, 3.0, 1.5, 0.25, fill=tint(STEEL, 0.55), width=0.9)
    c.circle((0, 0), 0.75, fill=STEEL, width=0.9)
    c.rounded_rect(-3.0, -0.28, -1.5, 0.28, 0.1, fill=tint(STEEL, 0.3), width=0.8)
    c.rounded_rect(-3.4, -0.9, -3.0, 0.9, 0.15, fill=tint(STEEL, 0.3), width=0.8)
    c.rounded_rect(3.0, -0.35, 11.0, 0.35, 0.1, fill=tint(STEEL, 0.4), width=0.9)
    x, r = 15.2, 1.7
    for s in (-1, 1):
        c.path([(11.0, s * 0.35), (12.6, s * 2.55), (17.4, s * 2.55), (17.4, s * 2.15), (12.9, s * 2.15), (11.0, s * -0.1)], closed=True,
               fill=tint(STEEL, 0.4), width=0.9)
        c.rounded_rect(13.6, min(s * r, s * 2.15), 16.8, max(s * r, s * 2.15), 0.1, fill=CORK, width=0.7)
    c.segment((12.75, -3.4), (12.75, 3.0), width=1.8, color=STEEL)
    c.rounded_rect(11.95, -3.8, 13.55, -3.4, 0.12, fill=tint(STEEL, 0.3), width=0.8)
    c.circle((x, 0), r, fill="white", width=1.1)
    c.circle((x, 0), r - 0.32, fill="white", width=0.8)
    for words, p, q in (("rod of the stand", (0, 3.6), (0, 0.5)), ("boss, with its screw", (0.2, -3.6), (0.9, -1.3)), ("arm", (7.2, 2.0), (7.2, 0.45)),
                        ("cork", (18.7, 3.7), (16.2, 2.0)), ("neck of the flask", (19.0, -3.7), (16.2, -1.4)), ("screw for the jaws", (9.2, -4.6), (11.9, -3.65))):
        c.segment((p[0], p[1] + (-0.4 if p[1] > q[1] else 0.4)), q, width=0.6, color="muted")
        c.text(p, words, gap=0, size="small")
