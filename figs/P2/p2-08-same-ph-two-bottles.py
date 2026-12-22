"""P2, Chapter 8, fig:pro-same-ph-two-bottles. Hydrochloric acid and vinegar at pH 2.42: equal ions, unequal stores."""

import random

from _p2_08 import PROTON, ph, weak_h

from chb.figlib import FULL, figure, tint

GREY = "#C9CED6"
H3O = weak_h(0.83)
WHOLE = round((0.83 - H3O) / H3O)                      # whole molecules for each one that is split
assert round(ph(H3O), 2) == 2.42 and WHOLE == 218
COLS, ROWS, D = 22, 10, 0.36


@figure("p2-08-same-ph-two-bottles", size=(FULL, 2.55), kind="particles",
        alt="Two boxes of the same size. In the left one, hydrochloric acid, there is one H3O+ and one chloride ion and "
            "nothing else. In the right one, vinegar, there is one H3O+ and one ethanoate ion among 218 whole molecules "
            "of ethanoic acid.")
def same_ph_two_bottles(c):
    w, h = COLS * D + 0.3, ROWS * D + 0.3
    rnd = random.Random(3)
    cells = [(i, j) for j in range(ROWS) for i in range(COLS)]
    ion, base = (15, 6), (5, 3)
    assert len(cells) == WHOLE + 2
    for k, x0 in enumerate((0, w + 0.8)):
        c.path([(x0, 0), (x0 + w, 0), (x0 + w, h), (x0, h)], closed=True, width=0.9, fill="#F7F9FB")
        for i, j in cells:
            x, y = x0 + 0.15 + (i + 0.5) * D, 0.15 + (j + 0.5) * D
            if (i, j) == ion:
                c.circle((x, y), 0.2, n=36, fill=tint(PROTON, 0.25), width=0.9)
                c.segment((x - 0.1, y), (x + 0.1, y), width=1.2)
                c.segment((x, y - 0.1), (x, y + 0.1), width=1.2)
            elif (i, j) == base:
                c.circle((x, y), 0.2, n=36, fill="#E9C46A" if k == 0 else GREY, width=0.9)
                c.segment((x - 0.1, y), (x + 0.1, y), width=1.2)
            elif k == 1:
                x, y = x + rnd.uniform(-0.03, 0.03), y + rnd.uniform(-0.03, 0.03)
                c.circle((x - 0.04, y), 0.1, n=20, fill=GREY, width=0.35)
                c.circle((x + 0.09, y), 0.055, n=16, fill=tint(PROTON, 0.25), width=0.35)
        c.text((x0 + w / 2, h + 0.12), ("hydrochloric acid", "vinegar")[k], pos="above", gap=0)
        c.label((x0 + w / 2, -0.15), ("c = 0.0038\\ \\mathrm{mol/L}", "c = 0.83\\ \\mathrm{mol/L}")[k], pos="below", gap=0)
        c.label((x0 + w / 2, -0.75), "\\mathrm{pH} = 2.42", pos="below", gap=0)
    c.view(-0.1, 2 * w + 0.9, -1.25, h + 0.65)
