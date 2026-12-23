"""E1, Chapter 10, fig:glu-thin-beats-thick. The strength of a joint against the thickness of its layer, for steel and for concrete."""

from _e1_10 import CHAIN, GLUE_EDGE, NITROGEN, OTHER, frame, page, words

from chb.figlib import FULL, figure

STEEL = (("polished", 0.20, (13.8, 9.5, 3.3), CHAIN, "solid"), ("ground", 3.54, (18.2, 12.4, 6.5), OTHER, "dashed"), ("roughest", 8.52, (19.2, 15.4, 10.2), GLUE_EDGE, "densely dashed"))
CONCRETE = (("glue 1", (9.90, 13.84, 15.27, 15.93, 11.04, 9.61, 8.55), CHAIN, "solid"), ("glue 2", (11.66, 15.07, 17.20, 17.51, 17.29, 8.42, 7.98), OTHER, "dashed"),
            ("glue 3", (15.30, 16.55, 17.96, 18.94, 18.20, 10.67, 9.39), GLUE_EDGE, "densely dashed"))


@figure("e1-10-thin-beats-thick", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of the strength in megapascals from 0 to 20 against the thickness of the layer. Left, steel, 0.25, 0.5 and 1 mm: three lines that all fall, polished from 13.8 to 3.3, ground from "
            "18.2 to 6.5, roughest from 19.2 to 10.2. Right, concrete, 1 to 7 mm: three lines that rise up to 4 mm, to 16, 17.5 and 19, and then fall to between 8 and 9.4.")
def thick(c):
    page(c, FULL, 3.0)
    at = frame(c, 1.2, 1.3, 4.6, 4.9, (0, 0.25, 0.5, 0.75, 1.0), range(0, 21, 5), "layer, mm", "")
    for name, _, v, colour, dash in STEEL:
        pts = [at(x, y) for x, y in zip((0.25, 0.5, 1.0), v, strict=True)]
        c.path(pts, color=colour, width=1.7, dash=dash)
        for q in pts:
            c.point(q, color=colour)
        words(c, pts[-1][0] + 0.12, pts[-1][1], name, pos="right", gap=0)
    words(c, 3.5, 6.75, "steel")
    words(c, 0.45, 6.75, "MPa")
    at = frame(c, 8.2, 1.3, 3.9, 4.9, range(0, 8), range(0, 21, 5), "layer, mm", "")
    for k, (name, v, colour, dash) in enumerate(CONCRETE):
        pts = [at(x + 1, y) for x, y in enumerate(v)]
        c.path(pts, color=colour, width=1.7, dash=dash)
        for q in pts:
            c.point(q, color=colour)
        words(c, pts[-1][0] + 0.12, pts[-1][1] + (0.0, -0.3, 0.25)[k], name, pos="right", gap=0)
    words(c, 10.15, 6.75, "concrete")
    words(c, 7.45, 6.75, "MPa")
