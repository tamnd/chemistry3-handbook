"""O3, Chapter 4, fig:sup-half. The heat of each new water molecule at three ions in the gas."""

from _o3_04 import GREY, IN, OUT, WATERS, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

H = 3.1
INK = {"hydroxide": ("#BE123C", "solid"), "methoxide": (IN, "dashed"), "chloride": (OUT, "dash dot")}
LIQUID = 44.0                                              # kJ/mol, the heat of vaporization of water at 25 °C, @ex:sti-surface-molecule


@figure("o3-04-half-solvated", size=(FULL, H), kind="graph",
        alt="The heat of each added water molecule against its number, for three ions. Hydroxide falls from 113 to 41 kJ/mol over eight molecules, methoxide from 100 to 46 over "
            "four, chloride from 60 to 34 over seven. A dashed level line stands at 44.0 kJ/mol, liquid water.")
def waters(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0.5, 8.5), (0, 120), box=(1.3, 1.1, 13.0, 7.2))
    f.axes("", "", xticks=range(1, 9), yticks=range(0, 121, 20), grid=True)
    words(c, 7.1, 0.3, "which water molecule it is: the first, the second, ...")
    words(c, 1.2, 7.6, "heat set free, kJ/mol", pos="right")
    a, b = f.pts([0.5, 8.5], [LIQUID, LIQUID])
    c.segment(a, b, color=GREY, width=1.1, dash="dashed")
    for ion, (ink, dash) in INK.items():
        ys = WATERS[ion]
        ps = f.pts(list(range(1, len(ys) + 1)), ys)
        c.path(ps, color=ink, width=1.3, dash=dash)
        for p in ps:
            c.circle(p, 0.09, fill=ink, color=ink, width=0.6)
    words(c, *f.pts([1.25], [112])[0], r"hydroxide, $\mathrm{OH^-}$", INK["hydroxide"][0], "right")
    words(c, *f.pts([1.85], [92])[0], r"methoxide, $\mathrm{CH_3O^-}$", IN, "right")
    words(c, *f.pts([2.0], [37.5])[0], r"chloride, $\mathrm{Cl^-}$", OUT)
    words(c, *f.pts([8.45], [56])[0], "joining liquid water: 44.0", GREY, "left")
