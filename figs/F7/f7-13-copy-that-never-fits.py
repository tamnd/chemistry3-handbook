"""F7, Chapter 13, fig:wlp-copy. The corners of the floor and a copy that was pushed by the best slide up to 5.5 edges."""

import math

from _f7_13 import RIGHT, STEP, TURN, page, penrose

from chb.figlib import FULL, figure


@figure("f7-13-copy-that-never-fits", size=(FULL, 3.1), kind="drawing",
        alt="A round field of grey dots, the corners of the floor, and blue rings, the same corners after a push of about 5 edges. Where a ring lies round a dot it is filled green. Most rings are filled, but there are islands with open rings beside open dots.")
def f(c):
    page(c, FULL, 3.1)
    _, corners = penrose(7)
    place = {(round(x, 3) + 0.0, round(y, 3) + 0.0) for x, y in corners}
    core = [p for p in corners if math.hypot(*p) < 8]
    def share(q):
        return sum((round(x + q[0], 3) + 0.0, round(y + q[1], 3) + 0.0) in place for x, y in core) / len(core)
    best = max((q for q in corners if 0.1 < math.hypot(*q) < 5.5), key=lambda q: (round(share(q), 6), q))
    assert len(core) == 236 and round(100 * share(best)) == 75 and abs(math.hypot(*best) - 4.98) < 0.01
    s, o, box = 0.62, (4.7, 3.95), (0.15, 0.15, 9.25, 7.72)
    def seen(x, y):
        return box[0] + 0.12 < o[0] + s * x < box[2] - 0.12 and box[1] + 0.12 < o[1] + s * y < box[3] - 0.12
    pushed = {(round(x - best[0], 3) + 0.0, round(y - best[1], 3) + 0.0) for x, y in corners}
    c.rounded_rect(*box, 0.1, color="light", fill="#F8FAFC", width=0.9)
    for x, y in sorted(p for p in place if seen(*p)):
        both = (x, y) in pushed
        c.circle((o[0] + s * x, o[1] + s * y), 0.11 if both else 0.075, color=None, fill=RIGHT if both else "#6B7280")
    for x, y in sorted(p for p in pushed if seen(*p) and p not in place):
        c.circle((o[0] + s * x, o[1] + s * y), 0.1, color=TURN, width=1.1)
    for y, words in ((6.6, "corner of the floor"), (5.8, "corner of the copy"), (5.0, "both at one place")):
        c.circle((9.85, y), 0.1, **({"color": None, "fill": "#6B7280"} if y > 6 else {"color": TURN, "width": 1.1} if y > 5.5 else {"color": None, "fill": RIGHT}))
        c.text((10.1, y), words, size="small", pos="right")
    c.arrow((9.85, 3.9), (9.85 + s * math.hypot(*best), 3.9), color=STEP, width=2.0)
    c.text((9.75, 3.45), "the push: 4.98 edges", size="small", pos="right")
    c.text((9.75, 2.4), "75 of 100 corners fit", size="small", pos="right", color=RIGHT)
    c.text((9.75, 1.85), "and 25 do not", size="small", pos="right")
