"""F7, Chapter 2, fig:knd-chlorine. Methane with 0 to 4 chlorine atoms, with the axes and mirrors that are left."""

import numpy as np
from _f7 import page
from _f7_02 import box_name, ce, fits, half_turn, mirror, read, show, upright

from chb.figlib import FULL, figure

ROW = [("methane", "CH4", "Td", 24), ("chloromethane", "CH3Cl", "C3v", 6), ("dichloromethane", "CH2Cl2", "C2v", 4), ("trichloromethane", "CHCl3", "C3v", 6), ("tetrachloromethane", "CCl4", "Td", 24)]


@figure("f7-02-one-chlorine-two-chlorine", size=(FULL, 2.7), kind="molecule-3d",
        alt="Five molecules in a row, with 0, 1, 2, 3 and 4 chlorine atoms. The outer two have four blue axes of order three and 24 moves. The ones with one and with three chlorine atoms have one axis of order three, three orange mirrors and 6 moves. The one in the middle has a half-turn axis, two mirrors and 4 moves.")
def five(c):
    page(c, FULL, 2.7)
    for k, (file, formula, name, count) in enumerate(ROW):
        x = 1.35 + 2.69 * k
        model = read(file)
        mol, xyz = model
        kinds = [a.symbol for a in mol.with_hydrogens().atoms]
        centre = xyz[kinds.index("C")]
        out = [p - centre for p, s in zip(xyz, kinds, strict=True) if s != "C"]
        xyz = xyz - centre
        far = max(np.linalg.norm(p) for p in out)
        if k in (0, 4):
            parts = [("a", p, 3, far * 1.32) for p in out]
        elif k in (1, 3):
            odd = next(p - centre for p, s in zip(model[1], kinds, strict=True) if s != "C" and kinds.count(s) == 1)
            xyz = upright(xyz, odd)
            others = [p for p in xyz if abs(np.linalg.norm(p)) > 0.1 and abs(p[0]) + abs(p[2]) > 0.2]
            parts = [("a", (0, 1, 0), 3, far * 1.45), *[("p", (-p[2], 0, p[0]), far * 1.15) for p in others]]
        else:
            chlorine = [p - centre for p, s in zip(model[1], kinds, strict=True) if s == "Cl"]
            xyz = upright(xyz, chlorine[0] + chlorine[1])
            cl = next(p for p, s in zip(xyz, kinds, strict=True) if s == "Cl")
            assert fits(xyz, half_turn((0, 1, 0)))
            parts = [("a", (0, 1, 0), 2, far * 1.35), ("p", (cl[0], 0, cl[2]), far * 1.1), ("p", (-cl[2], 0, cl[0]), far * 1.1)]
        for kind, w, *_ in parts:
            assert kind == "a" or fits(xyz, mirror(w))
        scale = 0.62 if k == 0 else 0.5
        show(c, (mol, xyz), (*((24, 20) if k in (0, 4) else (38, 26)), scale, (x, 3.75)), parts)
        c.label((x, 1.35), ce(formula), pos="center")
        c.label((x, 0.85), box_name(name), pos="center")
        c.text((x, 0.35), f"{count} moves", size="footnotesize")
        if k:
            c.segment((x - 1.345, 0.2), (x - 1.345, 6.6), color="light", width=0.7)
