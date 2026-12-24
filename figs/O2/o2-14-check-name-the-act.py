"""O2, Chapter 14, fig:ser-check-act. Four stops of a protease in a wrong order."""

from _o2_14 import ENZYME, frame, page, panel, step, tag, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.5
SHOWN = (4, 1, 5, 2)                        # the states of the record behind the numbers 1 to 4


@figure("o2-14-check-name-the-act", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four numbered frames without arrows, each with the oxygen atom of the serine and the ring of histidine. 1: an acyl group on the serine as an ester, and a water molecule. 2: an "
            "amide, and a serine with its proton. 3: a middle with O minus and OH on the serine, and a ring with two protons. 4: a middle with O minus and the amine, and a ring with two protons.")
def four_stops(c):
    page(c, FULL, H)
    m = step("serine-protease-four-acts")
    b, w, h = 0.64, 6.6, 4.32
    for k, state in enumerate(SHOWN):
        x0, y0 = 0.08 + (w + 0.1) * (k % 2), 0.08 + (h + 0.08) * (1 - k // 2)
        panel(c, x0, y0, x0 + w, y0 + h, "muted", 0.98)
        c.polygon([(x0 + 0.05, y0 + 0.05), (x0 + w - 0.05, y0 + 0.05), (x0 + w - 0.05, y0 + 0.75), (x0 + 0.05, y0 + 0.75)], fill=tint(ENZYME, 0.86), color=None, layer=FILL)
        _, at = frame(c, m, state, x0 + 2.35, y0 + 2.1, bond=b, names={1: "R", 5: "R'", 7: ""} if state < 4 else {1: "R", 7: ""}, arrows=False)
        c.path([at(7), (at(7)[0], y0 + 0.75)], color="ink", width=1.1)
        tag(c, x0 + 0.4, y0 + h - 0.42, str(k + 1))
