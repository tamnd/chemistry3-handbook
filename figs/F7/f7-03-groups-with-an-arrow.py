"""F7, Chapter 3, fig:fbd-groups. The boxes that leave a place for an arrow, and the ones that do not."""

import numpy as np
from _f7_02 import X, Y, read
from _f7_03 import RED, dart, page, shown

from chb.figlib import FULL, figure

NONE = [(r"\mathrm{C_i}", "the centre"), (r"\mathrm{C}_{n\mathrm h}", "the mirror across"), (r"\mathrm{S}_{2n}", "the improper turn"),
        (r"\mathrm{D}_n,\ \mathrm{D}_{n\mathrm h},\ \mathrm{D}_{n\mathrm d}", "the axes across"), (r"\mathrm{T_d},\ \mathrm{O_h},\ \mathrm{I_h}", "the many axes")]


@figure("f7-03-groups-with-an-arrow", size=(FULL, 3.1), kind="drawing",
        alt="Left, four families of boxes that allow an arrow, each with a molecule: C1, bromochlorofluoromethane, the arrow may point anywhere; Cs, methanol, the arrow lies in the mirror; Cn, hydrogen peroxide, the arrow lies on the axis; Cnv, water, the arrow lies on the axis and in both mirrors. Right, a list of the boxes that allow none, with the reason: Ci the centre, Cnh the mirror across, S2n the improper turn, all D the axes across, the cube and the ball the many axes.")
def boxes(c):
    page(c, FULL, 3.1)
    c.text((3.55, 7.45), "an arrow is allowed")
    c.text((10.2, 7.45), "no arrow")
    c.segment((7.2, 0.3), (7.2, 7.6), color="muted", width=0.9)
    water, peroxide, methanol = read("water", (0, -1, 0)), read("hydrogen-peroxide"), read("methanol")
    cells = [(r"\mathrm{C_1}", "anywhere", read("bromochlorofluoromethane"), (20, 18), 0.55, (0.75, 0.7, 0.35), ()),
             (r"\mathrm{C_s}", "in the mirror", methanol, (35, 16), 0.62, None, "plane"),
             (r"\mathrm{C}_n", "on the axis", peroxide, (30, 14), 0.75, (0, 1, 0), [("a", Y, 2, 1.8)]),
             (r"\mathrm{C}_{n\mathrm v}", "on the axis", water, (30, 14), 0.8, (0, 1, 0), [("a", Y, 2, 1.7)])]
    for k, (name, words, model, way, scale, tip, parts) in enumerate(cells):
        x, y = 1.85 + 3.4 * (k % 2), 5.75 - 3.7 * (k // 2)
        v = (*way, scale, (x, y))
        if parts == "plane":
            assert all(abs(x) < 0.01 or min(np.linalg.norm(model[1] - np.array([-x, y0, z0]), axis=1)) < 0.03 for x, y0, z0 in model[1])
            shown(c, model, v, dart(c, v, (0, 0.5, 0.25), (0, 1.9, 0.95), RED, 2.4, 6), [("p", X, 1.7)])
        else:
            long = 1.15 / scale if k < 2 else 1.0 / scale
            tip = [t * long * 1.25 for t in tip]
            shown(c, model, v, dart(c, v, [0.3 * t for t in tip], tip, RED, 2.4, 6), parts)
        c.label((x - 1.4, y + 1.15), name, pos="center")
        c.text((x, y - 1.6), words, size="small")
    for k, (name, words) in enumerate(NONE):
        y = 6.4 - 1.3 * k
        c.label((7.6, y), name, pos="right", gap=0)
        c.text((7.6, y - 0.45), words, pos="right", gap=0, size="small", color="muted")
