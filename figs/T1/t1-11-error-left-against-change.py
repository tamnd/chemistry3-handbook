"""T1, Chapter 11, Section 3. Round 20: the last change beside the error that is left, for the reactants and for the argon."""

from _t1 import MARK, page, tint, words
from _t1_11 import ARGON, END, KEEP, REACT, RED, rounds

from chb.figlib import FULL, figure

H = 2.5
A, B = rounds(20)[-2:]
CHANGE = [b - a for a, b in zip(A, B)]
LEFT = [e - b for e, b in zip(END, B)]
assert [round(v, 2) for v in CHANGE] == [0.69, 0.60] and [round(v, 1) for v in LEFT] == [2.4, 23.5]
assert all(abs(k / (1 - k) * d - e) < 1e-9 for k, d, e in zip(KEEP, CHANGE, LEFT))


@figure("t1-11-error-left-against-change", size=(FULL, H), kind="drawing",
        alt="Two lines with bars, drawn to one scale. Reactants: the change of round 20 is a short bar of 0.69 mol, and the error that is left is a bar of 2.4 mol. Argon: the change is a bar of 0.60 mol, about as short, and the error that is left is a bar of 23.5 mol, ten times as long as the one of the reactants.")
def way(c):
    page(c, FULL, H)
    x0, per, h = 2.3, 0.43, 0.42
    for y, name, d, e, colour in ((4.75, "reactants", CHANGE[0], LEFT[0], REACT), (2.05, "argon", CHANGE[1], LEFT[1], ARGON)):
        words(c, 0.3, y, name, pos="right", gap=0, colour=colour)
        for v, z, ink, k, text in ((d, y + 0.35, RED, 0.35, f"{d:.2f} mol, the last change"), (e, y - 0.35, colour, 0.6, f"{e:.1f} mol are missing")):
            w = per * v
            c.path([(x0, z - h / 2), (x0 + w, z - h / 2), (x0 + w, z + h / 2), (x0, z + h / 2)], closed=True, color=ink, width=0.9, fill=tint(ink, k))
            if w < 8:
                words(c, x0 + w + 0.2, z, text, pos="right", gap=0, colour=ink)
            else:
                words(c, x0 + w / 2, z, text, colour=ink)
        c.segment((x0, y - 0.8), (x0, y + 0.8), width=1.2, layer=MARK)
    c.segment((x0, 0.45), (x0 + 10 * per, 0.45), width=1.0, arrow="<->")
    words(c, x0 + 10 * per + 0.2, 0.45, "10 mol", pos="right", gap=0, colour="mutedtext")
