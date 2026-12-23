"""A1, Chapter 13, fig:ubg-three-protons. The curve of phosphoric acid from three constants, with the climb around each proton."""

from _a1_05 import PHOSPHORIC, draw, ph_at, volume, way
from _a1_05 import graph as graph5
from _a1_13 import ANALYTE, STRUT, TITRANT, page
from chb.figlib import FULL, figure

H = 2.85
P = [(PHOSPHORIC, 0.1)]
CLIMB = {v: ph_at(v + 1, P) - ph_at(v - 1, P) for v in (25, 50, 75)}
assert [f"{ph_at(v, P):.2f}" for v in (0, 25, 37.5, 50, 75)] == ["1.63", "4.70", "7.20", "9.66", "12.18"]
assert (f"{CLIMB[25]:.1f}", f"{CLIMB[50]:.1f}", f"{CLIMB[75]:.2f}") == ("2.2", "2.2", "0.04")


@figure("a1-13-three-protons-predicted", size=(FULL, H), aspect="auto", kind="graph",
        alt="The predicted pH against the volume of base. Around 25 mL the curve climbs by 2.2 within 2 mL, around 50 mL by 2.2 again, and around 75 mL by 0.04, where nothing can be seen.")
def protons(c):
    page(c, FULL, H)
    f = graph5(c, (0, 90), (0, 14), (1.2, 1.15, 13.0, 6.1), (0, 25, 37.5, 50, 75), range(0, 15, 2))
    for v, words, y in ((25, "2.2", 2.2), (50, "2.2", 6.6), (75, "0.04", 9.6)):
        c.segment(f(v, 0), f(v, 14), color=TITRANT, width=1.0, dash="dashed")
        c.text(f(v + 0.8, y), STRUT + "climbs by", pos="right", gap=2)
        c.text(f(v + 0.8, y - 1.15), STRUT + words, pos="right", gap=2)
    for v, words in ((25, "one proton"), (50, "two protons"), (75, "three")):
        c.text(f(v - 0.8, 13.1), STRUT + words, pos="left", color=TITRANT, gap=2)
    draw(c, f, way(lambda p: volume(p, P), 0, 90), ANALYTE, 2.4)
    for v in (0, 25, 37.5, 50, 75):
        c.circle(f(v, ph_at(v, P)), 0.1, n=24, fill="white", color=ANALYTE, width=1.3)
