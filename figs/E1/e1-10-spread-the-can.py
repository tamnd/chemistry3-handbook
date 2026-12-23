"""E1, Chapter 10, fig:glu-spread-the-can. How thick the dry film is when a can is spread over more and more wall."""

from _e1_10 import CHAIN, GLUE_EDGE, OTHER, frame, page, words

from chb.figlib import FULL, figure

SHARE, TOP = 0.40, 120                                      # the part of the volume that is solid; the end of the axis in µm
CANS = ((2.5, "2.5 litres", GLUE_EDGE, "dotted"), (5, "5 litres", OTHER, "dashed"), (10, "10 litres", CHAIN, "solid"))


def dry(litres, metres):
    """The thickness of the dry film in µm: litres on so many square metres are millimetres."""
    return 1000 * SHARE * litres / metres


@figure("e1-10-spread-the-can", size=(FULL, 2.75), kind="graph",
        alt="Three falling curves of the thickness of the dry film in micrometres against the area in square metres, for cans of 2.5, 5 and 10 litres. A horizontal dashed line stands at "
            "40 micrometres, and the curves cross it at 25, 50 and 100 square metres. At 150 square metres the curve of the large can is at 27.")
def spread(c):
    assert dry(10, 100) == 40 and round(dry(10, 150)) == 27
    page(c, FULL, 2.75)
    at = frame(c, 1.5, 1.15, 9.4, 4.9, range(0, 201, 50), range(0, 121, 20), "wall in square metres", "dry film in µm")
    c.segment(at(0, 40), at(200, 40), color="ink", width=0.8, dash="dashed")
    for litres, name, colour, dash in CANS:
        first = 1000 * SHARE * litres / TOP
        pts = [at(m, dry(litres, m)) for m in [first + (200 - first) * (k / 90) ** 1.6 for k in range(91)]]
        c.path(pts, color=colour, width=1.8, dash=dash)
        c.point(at(litres / 0.1, 40), color=colour)
        words(c, 11.1, at(0, dry(litres, 200))[1] + {10: 0.05, 5: 0.0, 2.5: -0.27}[litres], name, pos="right")
    words(c, 11.1, at(0, 40)[1] + 0.05, ["as the can", "promises"], pos="right")
