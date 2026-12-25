"""O3, Chapter 13: three views collision."""

from _o3_13 import IN, INK, IODINE, OUT, atom, camera, frame, group, lines, page, words
from chb.figlib import FULL, figure


@figure("o3-13-three-views-collision", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three frames. (a) In the laboratory: two thin beams cross in a chamber, with a plate above the crossing. (b) What "
            "the particles do: a chloride ion flies to a molecule of iodomethane from the side of its three H atoms. (c) On "
            "paper: a point on a map of speeds, with an arrow from the middle to it.")
def three_views_collision(c):
    page(c, FULL, 2.3)
    for k, t in enumerate(("(a) in the laboratory", "(b) what the particles do", "(c) on paper")):
        x = 0.15 + 4.5 * k
        frame(c, x, 0.75, x + 4.22, 5.6)
        words(c, x + 2.12, 0.35, t)
    c.rounded_rect(0.55, 1.3, 3.95, 5.1, 0.35, color=INK, width=1.6)
    c.segment((1.2, 4.5), (3.3, 4.5), color=INK, width=3.0)
    c.arrow((0.75, 2.6), (3.75, 2.6), color=IN, width=1.6)
    c.arrow((2.25, 1.45), (2.25, 3.55), color=OUT, width=1.6)
    words(c, 2.25, 4.78, "plate", "mutedtext")
    atom(c, "Cl", 5.35, 3.2)
    c.arrow((5.8, 3.2), (6.5, 3.2), color=IN, width=1.4)
    group(c, 7.35, 3.2, iodine=0.9)
    lines(c, 6.75, 1.65, ["one ion and one molecule,", "and nobody else"], "mutedtext")
    camera(c, 11.27, 3.3, 1.7)
    c.arrow((11.27, 3.3), (12.45, 3.95), color=IODINE, width=1.4)
    c.circle((12.55, 4.0), 0.1, fill=IODINE, color=None, layer=3)
    words(c, 11.27, 1.2, "a point for each iodide ion", "mutedtext")
