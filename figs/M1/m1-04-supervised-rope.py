"""M1, Chapter 4, fig:stg-supervised-rope. A trained person at a hood draws a thread from the border of two liquids. No label tells an amount or a strength."""

from _m1_04 import THREE, TWO, page, tint, words
from _m1_04_person import GOOD, hood, person

from chb.figlib import FULL, MARK, figure

S, X, Y = 1.12, 5.1, 0.75
B, WIDE, LOW, HIGH = X + 1.75 * S, 0.9, Y, 1.25          # the beaker in the hood


@figure("m1-04-supervised-rope", size=(FULL, 3.0), kind="drawing",
        alt="A person with goggles, gloves and a white coat sits at a fume hood from the side. The glass of the hood is between the face and a beaker with two liquids, one on the other. The gloved hand holds a tool "
            "that lifts a white thread from the border between the two liquids. Words name the goggles, the gloves, the hood and the border.")
def rope(c):
    page(c, FULL, 3.0)
    tip = (B - 0.1, Y + 2.15)
    hood(c, (X, Y), S, sash=2.05, duct=0.3)
    reach = ((tip[0] - 0.62 - (X - 1.3 * S)) / S, (tip[1] + 0.02 - (Y + 1.95 * S)) / S)
    person(c, (X - 1.3 * S, Y + 1.95 * S), S, reach=reach)
    x0, x1 = B - WIDE / 2, B + WIDE / 2
    border = LOW + 0.55
    c.polygon([(x0, LOW), (x1, LOW), (x1, border), (x0, border)], fill=tint(TWO, 0.7), color=None)
    c.polygon([(x0, border), (x1, border), (x1, border + 0.42), (x0, border + 0.42)], fill=tint(THREE, 0.75), color=None)
    c.segment((x0, border + 0.42), (x1, border + 0.42), color=THREE, width=0.7)
    c.path([(x0 - 0.06, LOW + HIGH), (x0, LOW + HIGH - 0.08), (x0, LOW), (x1, LOW), (x1, LOW + HIGH)], width=1.1)
    c.polygon([(x0 + 0.02, border + 0.05), (B - 0.2, border + 0.12), (tip[0] - 0.05, border + 0.5), (tip[0] - 0.05, tip[1]), (tip[0] + 0.05, tip[1]), (tip[0] + 0.05, border + 0.5), (B, border + 0.12),
               (x1 - 0.02, border + 0.05), (x1 - 0.02, border - 0.05), (x0 + 0.02, border - 0.05)], fill="white", color="ink", width=0.7, layer=MARK)
    c.segment(tip, (tip[0] - 0.62, tip[1] + 0.02), color="ink", width=2.0, layer=MARK)
    words(c, 0.35, 6.35, "goggles", pos="right")
    c.segment((1.8, 6.35), (X - 0.98 * S, Y + 3.0 * S), color="muted", width=0.6)
    words(c, 4.72, 1.7, "gloves")
    c.segment((5.1, 1.95), (tip[0] - 0.85, tip[1] - 0.14), color="muted", width=0.6)
    for y, t, q in ((6.2, "the hood", (X + 3.2 * S, 5.55)), (3.6, "the thread, wet with both", (tip[0] + 0.03, tip[1] - 0.45)), (1.6, "the border", (x1, border))):
        words(c, 9.6, y, t, pos="right")
        c.segment((9.45, y), q, color="muted", width=0.6)
    assert GOOD
