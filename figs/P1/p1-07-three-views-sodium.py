"""P1, Chapter 7, fig:per-three-views-sodium. Sodium meets water, in three views."""

from _p1_07 import ACC, boxes, fill, hund, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

WATER, METAL = "#7DB7DE", "#9AA3AE"


@figure("p1-07-three-views-sodium", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of sodium on water. What you see: a ball of metal that runs over the water and leaves bubbles. "
            "What the particles do: a sodium atom with ten electrons close to the nucleus and one far out, and an arrow "
            "that takes this one away. What the symbols say: the equation, and the atom as neon with one electron in 3s.")
def three_views_sodium(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(0.5, 1.0), (9.5, 1.0), (9.5, 4.6), (0.5, 4.6)], fill=tint(WATER, 0.55), color="none", width=0)
    see.path([(0.5, 6.6), (0.5, 1.0), (9.5, 1.0), (9.5, 6.6)], width=1.4)
    see.segment((0.5, 4.6), (9.5, 4.6), width=0.8, color="#4B8DB8")
    for x, y, r in ((5.2, 4.9, 0.16), (5.7, 5.3, 0.12), (6.1, 4.85, 0.2), (6.7, 5.2, 0.12), (7.2, 4.8, 0.15), (7.9, 5.1, 0.1),
                    (4.7, 5.5, 0.12), (6.4, 5.8, 0.1)):
        see.circle((x, y), r, fill="white", color="#4B8DB8", width=0.6)
    see.circle((3.7, 4.8), 0.8, fill=tint(METAL, 0.45), width=0.9)
    see.arrow((3.0, 6.7), (1.2, 6.7), width=1.2)
    # the atom: ten electrons near, one far
    held = fill(11)
    assert held == {"1s": 2, "2s": 2, "2p": 6, "3s": 1}
    do.circle((4.6, 5.2), 3.6, fill=tint(ACC, 0.86), color=None)
    do.circle((4.6, 5.2), 1.35, fill=tint(ACC, 0.45), color=None)
    do.point((4.6, 5.2), r=2.2)
    do.label((4.6, 5.2), r"\mathrm{11+}", pos="below", gap=4)
    do.text((4.6, 3.1), "10 electrons", pos="center")
    do.point((7.0, 7.2), r=2.6, color=ACC)
    do.arrow((7.2, 7.4), (9.0, 9.1), color=ACC, width=1.4)
    do.text((4.6, 0.75), "one far electron leaves", pos="center")
    # the symbols
    symbols.label((5, 8.7), r"2\,\mathrm{Na} + 2\,\mathrm{H_2O}", pos="center")
    symbols.label((5, 7.4), r"\to 2\,\mathrm{NaOH} + \mathrm{H_2}", pos="center")
    symbols.label((5, 5.0), r"\mathrm{Na:\ [Ne]\,3s^1}", pos="center")
    boxes(symbols, 4.3, 2.0, hund("3s", 1), "3s", u=1.4)
