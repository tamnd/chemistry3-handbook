"""B3, Chapter 14, fig:cpr-near-or-far. Eighteen good letters and two wrong ones: beside GG and at the far end (results of Sternberg 2014, letters invented)."""

from _b3 import DNA, RIGHT, RNA, WRONG, cross, hook, page, tint
from _b3_01 import words
from _b3_14 import TARGET, row
from _b3_strand import partner
from chb.figlib import FULL, figure

PITCH, ORANGE = 0.42, "#B45309"
GUIDE = TARGET.replace("T", "U")
OTHER = {"A": "C", "C": "A", "G": "T", "T": "G"}


def half(c, y, bad, held):
    x, n = 0.35, 20
    text = "".join(OTHER[a] if k in bad else a for k, a in enumerate(TARGET))
    under = partner(text)
    blue, pink = dict.fromkeys(range(23), tint(DNA, 0.86)), dict.fromkeys(range(20), tint(RNA, 0.86))
    good = {k for k in range(n) if k not in bad}
    down = 0.62 if held else 0
    for k in range(23):
        u = x + (k + 0.5) * PITCH
        if held and k in good:
            c.segment((u, y - 0.6 - down), (u, y - 1.2 - down), color=tint(RNA, 0.3), width=1.5)
        else:
            c.segment((u, y), (u, y - 0.6), color=tint(DNA, 0.4), width=1.5)
    red = {k: tint(WRONG, 0.7) for k in bad}
    row(c, x, y, text + "TGG", PITCH, 0.42, fills={**blue, 21: "#FDE7C8", 22: "#FDE7C8", **red}, line=DNA)
    if held:
        a = len(bad)
        row(c, x, y - 0.6, under[:a], PITCH, 0.42, fills=red, line=DNA)
        row(c, x + a * PITCH, y - 0.6 - down, under[a:], PITCH, 0.42, fills=blue, line=DNA)
        row(c, x + n * PITCH, y - 0.6, partner("TGG"), PITCH, 0.42, fills=blue, line=DNA)
        row(c, x + a * PITCH, y - 1.2 - down, GUIDE[a:], PITCH, 0.42, fills=pink, line=RNA)
        row(c, x, y - 1.75 - down, GUIDE[:a], PITCH, 0.42, fills=pink, line=RNA)
        c.segment((x + a * PITCH + 0.05, y - 1.41 - down), (x + a * PITCH - 0.05, y - 1.55 - down), color=RNA, width=1.2)
    else:
        row(c, x, y - 0.6, under + partner("TGG"), PITCH, 0.42, fills={**blue, **red}, line=DNA)
        row(c, x, y - 1.6, GUIDE, PITCH, 0.42, fills=pink, line=RNA)
    v = x + 23 * PITCH + 0.35
    (hook if held else cross)(c, v + 0.15, y - 0.05, 0.16)
    words(c, v + 0.45, y - 0.05, "held" if held else "not held", "right", RIGHT if held else WRONG)
    words(c, v, y - 0.6, "18 letters fit", "right")
    words(c, v, y - 1.1, "2 at the far end" if held else "2 beside GG", "right")
    words(c, v, y - 1.55, "are wrong", "right")


@figure("b3-14-wrong-letter-near-or-far", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two double strands with the same twenty letters and GG at the right, except for two red letters. Above, the red pairs stand right beside GG: the helix is shut and the guide of RNA lies free under it, not held. Below, the red pairs stand at the far left end: eighteen letters of the lower strand are paired with the guide, and the DNA is held.")
def near_or_far(c):
    page(c, FULL, 2.55)
    half(c, 6.05, (18, 19), False)
    half(c, 3.2, (0, 1), True)
