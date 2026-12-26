"""P7, Chapter 1, fig:mob-check-share. The share of the positive ion in eight thin solutions."""

from _p7 import CATION, STRUT, page
from _p7_numbers import MOLAR

from chb.figlib import BACK, FULL, MARK, figure

SALTS = ((r"\mathrm{HNO_3}", "H+", "NO3-"), (r"\mathrm{HCl}", "H+", "Cl-"), (r"\mathrm{CH_3COONa}", "Na+", "Ac-"), (r"\mathrm{KNO_3}", "K+", "NO3-"),
         (r"\mathrm{KCl}", "K+", "Cl-"), (r"\mathrm{AgNO_3}", "Ag+", "NO3-"), (r"\mathrm{NaCl}", "Na+", "Cl-"), (r"\mathrm{NaOH}", "Na+", "OH-"))
SHARE = [MOLAR[a] / (MOLAR[a] + MOLAR[b]) for _, a, b in SALTS]
assert [round(s, 3) for s in SHARE] == [0.832, 0.823, 0.555, 0.513, 0.497, 0.474, 0.403, 0.210]


@figure("p7-01-check-share", size=(FULL, 2.7), kind="graph",
        alt="Eight lines with a point for the share of the positive ion, from 0 to 1. Nitric acid 0.83, hydrochloric acid 0.82, "
            "sodium ethanoate 0.56, potassium nitrate 0.51, potassium chloride 0.50, silver nitrate 0.47, sodium chloride 0.40, "
            "sodium hydroxide 0.21. A dashed line stands at one half.")
def check_share(c):
    page(c, FULL, 2.7)
    x0, w, y0, step = 2.4, 9.0, 1.15, 0.62
    top = y0 + 8 * step
    for t in range(0, 11, 2):
        c.segment((x0 + w * t / 10, y0), (x0 + w * t / 10, top), color="light", width=0.5, layer=BACK)
        c.text((x0 + w * t / 10, y0 - 0.06), STRUT + f"{t / 10:g}", pos="below", gap=0)
    c.segment((x0, y0), (x0 + w, y0), width=0.6)
    c.segment((x0 + w / 2, y0), (x0 + w / 2, top + 0.1), dash="dashed", width=0.9)
    c.text((x0 + w / 2, top + 0.1), STRUT + "one half", pos="above", gap=0)
    for j, ((name, _, _), s) in enumerate(zip(SALTS, SHARE, strict=True)):
        y = y0 + step * (7.5 - j)
        c.label((x0 - 0.2, y), name, pos="left")
        c.segment((x0, y), (x0 + w * s, y), color=CATION, width=1.0)
        c.circle((x0 + w * s, y), 0.1, color=CATION, width=0.5, fill=CATION, layer=MARK)
        c.text((x0 + w + 0.3, y), STRUT + f"{s:.2f}", pos="right", gap=0)
    c.text((x0 + w / 2, 0.32), STRUT + "share of the positive ion in the current")
