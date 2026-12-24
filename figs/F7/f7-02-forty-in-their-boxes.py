"""F7, Chapter 2, fig:knd-forty. The forty molecules of the drawer, sorted into the fourteen boxes, with the numbers of the drawer. The lists are counted by a program from the records."""

import numpy as np
from _f7 import page
from _f7_02 import BOXES, DRAWER, box_name, ce, read, show

from chb.figlib import FULL, figure

VIEW = {"Oh": (24, 18, 0.28), "Td": (24, 18, 0.42), "D6h": (15, 28, 0.2), "D4h": (22, 26, 0.26), "D3h": (18, 30, 0.35), "D3d": (38, 18, 0.28), "D2h": (30, 20, 0.29),
        "C4v": (28, 16, 0.27), "C3v": (30, 16, 0.34), "C2v": (50, 14, 0.58), "C2": (20, 14, 0.42), "Cs": (60, 12, 0.38), "Doh": (58, 14, 0.29), "Cov": (58, 14, 0.36)}


@figure("f7-02-forty-in-their-boxes", size=(FULL, 3.6), kind="drawing",
        alt="Fourteen boxes with names, numbers of moves and formulas. D infinity h: BeCl2, CO2, CS2, C2H2, XeF2. C infinity v: COS, N2O, HCN. Oh, 48: SF6. Td, 24: CH4, SiH4, CCl4. D6h, 24: C6H6. D4h, 16: XeF4. D3h, 12: BF3, SO3, PF5. D3d, 12: C2H6. D2h, 8: C2H4. C4v, 8: BrF5. C3v, 6: seven molecules. C2v, 4: ten molecules. C2, 2: H2O2. Cs, 2: CH3OH, C2H5OH.")
def boxes(c):
    page(c, FULL, 3.6)
    assert sorted(f for *_, m in BOXES for _, f in m) == sorted(DRAWER) and len(set(DRAWER)) == 40
    # three columns; the heights are given in lines of formulas
    columns = [BOXES[:5], BOXES[5:10], BOXES[10:]]
    wide = (4.55, 3.4, 5.2)
    per = (2, 1, 2)
    x = 0.1
    for col, w, many in zip(columns, wide, per, strict=True):
        lines = [max(2, -(-len(m) // many)) for *_, m in col]
        unit = (9.0 - 0.12 * (len(col) - 1)) / (sum(lines) + 0.55 * len(col))
        y = 9.07
        for (name, count, molecules), n in zip(col, lines, strict=True):
            h = unit * (n + 0.55)
            c.rounded_rect(x, y - h, x + w, y, 0.12, color="muted", width=0.9)
            c.label((x + 0.5, y - 0.36), box_name(name), pos="center")
            c.text((x + 0.5, y - 0.84), str(count) if count else "no end", size="footnotesize", tick=True)
            turn, tilt, scale = VIEW[name]
            model = read(molecules[0][0])
            assert np.isfinite(model[1]).all()
            show(c, model, (turn, tilt, scale, (x + 1.45, y - h / 2)))
            across = 1 if name == "Cs" else many
            step = (w - 1.95) / many if w < 5 else 1.5
            for k, (_, formula) in enumerate(molecules):
                at = (x + 2.35 + step * (k % across), y - h / 2 + 0.43 * ((-(-len(molecules) // across) - 1) / 2 - k // across))
                c.label(at, str(DRAWER.index(formula) + 1), pos="left", gap=0, color="muted", tick=True)
                c.label((at[0] + 0.08, at[1]), ce(formula), pos="right", gap=0)
            y -= h + 0.12
        x += w + 0.1
