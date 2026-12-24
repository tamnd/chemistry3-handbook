"""F7, Chapter 9, fig:see-bf3. The four places of boron trifluoride with their patterns; the breath is missing in the infrared."""

from _f7 import page, row
from _f7_08 import MODES, pattern, ruler
from _f7_09 import INFRARED, lights, places

from chb.figlib import FULL, figure

PICTURE = {480: (0, 1.75), 691: (2, 5.25), 888: (3, 8.45), 1449: (4, 11.75)}


@figure("f7-09-bf3-one-band-missing", size=(FULL, 2.7), kind="graph",
        alt="A ruler of wavenumbers from 400 to 1600 with four patterns of boron trifluoride. At 480, row E prime, 691, row A2 double prime, and 1449, row E prime, there is a mark for an infrared band. At 888, row A1 prime, the breath, there is only a broken line and the word zero.")
def missing(c):
    page(c, FULL, 2.7)
    x = ruler(c, 400, 1600, 0.6, 12.9, 0.95, 200)
    c.label((6.75, 0.2), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
    light = lights("D3h")[0]
    for v, r in places("BF3"):
        k, at = PICTURE[int(v)]
        m = MODES["bf3"][k]
        assert m.row == r and abs(m.place / v - 1) < 0.05
        flat = r == "A2''"
        pattern(c, "bf3", k, (at, 4.95), 0.72, 0.55, look="side" if flat else "top", turn=20 if flat else 0, tilt=20 if flat else 0)
        c.segment((x(v), 1.95), (at, 2.55), color="muted", width=0.7)
        c.label((at - 0.55, 2.95), f"{v:.0f}", pos="center")
        c.label((at + 0.55, 2.95), row(r), pos="center", color=INFRARED if r in light else "mutedtext")
        if r in light:
            c.segment((x(v), 0.95), (x(v), 1.85), color=INFRARED, width=4.0)
        else:
            c.segment((x(v), 0.95), (x(v), 1.85), color="muted", width=1.2, dash="dashed")
            c.text((x(v) + 0.15, 1.45), "zero", pos="right", gap=0, size="small", color="mutedtext")
