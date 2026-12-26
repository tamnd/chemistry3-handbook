"""I2, Chapter 1, fig:wer-luteo. The cobalt of the yellow salt with its six nitrogen atoms, with the distances of the record 2106540
(atom Co4) and ideal directions."""

import math

from _i2_01 import model, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

COLOURS = "real"
# distances round Co4 in pm, computed from the record, on three axes at right angles; the opposite atom is at the same distance
WAYS = (195.5, 195.9, 198.3)
AXES = ((0.0, 1.0, 0.0), (0.59, 0.0, 0.8074), (0.8074, 0.0, -0.59))
HALF = tuple(tuple(w * u for u in a) for w, a in zip(WAYS, AXES, strict=True))
SIX = [p for a in HALF for p in (a, tuple(-u for u in a))]


@figure("i2-01-luteo-in-space", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="A cobalt with six nitrogen atoms round it in space: above, below, and four in a ring. Beside it a table of the distances: 195.5 pm "
            "for the two above and below, 195.9 pm and 198.3 pm for the two pairs of the ring. The next atom that is not hydrogen is a chlorine at 431 pm.")
def luteo_in_space(c):
    page(c, FULL, 2.75)
    ways = [math.hypot(*p) for p in HALF]
    assert [round(w, 1) for w in ways] == [195.5, 195.9, 198.3]
    for a in HALF:                                      # neighbours stand at right angles
        for b in HALF:
            if a is not b:
                cos = sum(u * v for u, v in zip(a, b, strict=True)) / math.hypot(*a) / math.hypot(*b)
                assert abs(math.degrees(math.acos(cos)) - 90) < 0.1
    at = model(c, (3.7, 3.45), "Co", [("N", p) for p in SIX], 20, 20, 0.0125, "#2563EB", rm=0.5, r=0.42)
    for k, words, dx in ((0, "195.5 pm", 0.62), (2, "195.9 pm", 0.0), (4, "198.3 pm", 0.5)):
        x, y = at[k]
        side = "right" if dx else "center"
        c.text((x + dx, y if dx else y - 0.72), words, pos=side, gap=0, color="#1D4ED8")
    t = tb.Table(c, [["above and below", "195.5"], ["one pair of the ring", "195.9"], ["other pair of the ring", "198.3"],
                     ["next, a chlorine", "431"]], head=["neighbours of Co", "pm"], height=0.8, widths=[4.3, 1.4], at=(7.4, 5.55),
                 align=["left", "right"])
    t.tint(row=3, color="#15803D", k=0.84)
    c.text((7.5, 0.95), "hydrogen atoms are left out", pos="right", gap=0, color="muted")
