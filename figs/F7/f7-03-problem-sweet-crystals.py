"""F7, Chapter 3, fig:fbd-sweet. Five crystals and their classes, for a problem."""

from _f7 import group
from _f7_03 import E3, covered, gem, page, spin

from chb.figlib import FULL, figure

ROW = [("sugar", "C2", 0.85), ("salt", "Oh", 0.85), ("quartz", "D3", 0.95), ("calcite", "D3d", 0.85), ("tourmaline", "C3v", 0.95)]
WAY = {"C2": ((0, 1, 0), 2), "Oh": ((0, 1, 0), 4), "D3": ((0, 1, 0), 3), "D3d": ((0, 1, 0), 3), "C3v": ((0, 1, 0), 3)}


@figure("f7-03-problem-sweet-crystals", size=(FULL, 1.95), kind="crystal",
        alt="Five crystals drawn as bodies with flat faces. Sugar, class C2: a tablet whose two ends are different. Salt, class Oh: a cube. Quartz, class D3: a prism with six sides and points at both ends, with a small slanted face at every second corner. Calcite, class D3d: a slanted box. Tourmaline, class C3v: a prism with a point at the upper end and a flat lower end.")
def crystals(c):
    page(c, FULL, 1.95)
    for k, (name, box, scale) in enumerate(ROW):
        x = 1.4 + 2.67 * k
        way, n = WAY[box]
        assert covered(name, -E3) == (box in ("Oh", "D3d")) and covered(name, spin(360 / n, way)) and not covered(name, spin(180 / n, way))
        gem(c, name, (26, 18, scale, (x, 3.1)))
        c.text((x, 1.05), name)
        c.label((x, 0.4), group(box), pos="center")
