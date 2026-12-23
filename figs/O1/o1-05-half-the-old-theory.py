"""O1, Chapter 5, fig:trn-old-theory. What flat rings would foretell for each size, and the way out of the ring of six."""

from _o1_05r import CENTRE, COLD, DEAR, STRAIN, draw_chair, page, ph, tint, words

from chb.figlib import FULL, figure

H = 2.45
MISS = {n: abs(180 - 360 / n - 109.5) for n in range(3, 9)}
assert min(MISS, key=MISS.get) == 5 and min(STRAIN, key=lambda n: STRAIN[n] / n) == 6


@figure("o1-05-half-the-old-theory", size=(FULL, H), aspect="auto", kind="story",
        alt="On the left bars of the wrong part of each corner if rings were flat: 49.5 degrees for three carbon atoms, 19.5 for four, 1.5 for "
            "five, 10.5 for six, 19.1 for seven and 25.5 for eight. The first three are marked as right in their order and the last three as wrong. "
            "On the right a chair, whose corners all have 109.5 degrees.")
def old_theory(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 6), (0, 55), box=(1.0, 1.15, 8.0, 5.0))
    f.axes("", "", xticks=[], yticks=(0, 25, 50), over=0.0)
    c.text(f(0, 55) + (2.7, 0.55), "degrees that a flat corner is off")
    for k, (n, v) in enumerate(MISS.items()):
        ink = COLD if n < 6 else DEAR
        c.polygon([f(k + 0.25, 0), f(k + 0.75, 0), f(k + 0.75, v), f(k + 0.25, v)], fill=tint(ink, 0.72), color=ink, width=0.9,
                  dash="solid" if n < 6 else "dashed")
        c.text(f(k + 0.5, v) + (0, 0.28), f"{v:.1f}")
        words(c, f(k + 0.5, 0)[0], 0.82, str(n))
    c.text(f(4.2, 47), r"\strut foretold strain", color=DEAR)
    c.text(f(4.2, 40), r"\strut that is not there", color=DEAR)
    words(c, 4.5, 0.3, "carbon atoms in the ring")
    draw_chair(c, (10.8, 3.35), {}, size=1.25, color=CENTRE)
    words(c, 10.8, 1.75, "not flat: each corner")
    words(c, 10.8, 1.25, r"has $109.5^\circ$")
