"""P7, Chapter 3, fig:com-add-strange-salt. A silver ion in three waters: clean, with potassium nitrate, with sodium sulfate."""

from _p7 import ANION, CATION, GREY, STRUT, ion, page, tint
from _p7_03 import gamma

from chb.figlib import FULL, MARK, figure

WATERS = (("clean water", 0.0), (r"0.010 mol/kg $\mathrm{KNO_3}$", 0.01), (r"0.010 mol/kg $\mathrm{Na_2SO_4}$", 0.03))
MORE = [1 / gamma(i, 0.5) if i else 1.0 for _, i in WATERS]
assert [round(s, 3) for s in MORE] == [1.0, 1.106, 1.172]
MINUS = ((0.75, 0.42), (-0.55, 0.62), (0.15, -0.85), (-1.45, -0.55), (1.6, -0.75))
PLUS = ((1.5, 0.75), (-1.55, 0.8), (-0.75, -0.95), (0.95, -0.5), (0.45, 1.05), (-1.0, -0.1))


@figure("p7-03-add-strange-salt", size=(FULL, 3.1), kind="drawing",
        alt="Three pictures of a silver ion. In clean water it has no neighbours. With potassium nitrate, ions with one charge are around it, more minus "
            "ones near it. With sodium sulfate, minus ions with two charges. Under each, two bars: the solubility is 1, 1.106 and 1.172, "
            "the product of the activities is 1 each time.")
def salt_added(c):
    page(c, FULL, 3.1)
    for n, ((words, i_m), more) in enumerate(zip(WATERS, MORE, strict=True)):
        x, y = 2.3 + 4.43 * n, 5.65
        c.text((x, 7.45), STRUT + words)
        c.rounded_rect(x - 2.0, y - 1.35, x + 2.0, y + 1.4, 0.12, color=GREY, width=0.8, fill="white")
        c.circle((x, y), 0.38, color=CATION, width=1.6, fill=tint(CATION, 0.8), layer=MARK)
        c.label((x, y), r"\mathrm{Ag^+}", pos="center")
        for k, (dx, dy) in enumerate(MINUS):
            if n == 1:
                ion(c, x + dx, y + dy, -1, 0.13)
            elif n == 2 and k < 3:
                c.circle((x + dx, y + dy), 0.17, color=ANION, width=0.8, fill=ANION, layer=MARK)
                for s in (-0.055, 0.055):
                    c.segment((x + dx - 0.09, y + dy + s), (x + dx + 0.09, y + dy + s), color="white", width=0.9, layer=MARK)
        for k, (dx, dy) in enumerate(PLUS):
            if (n == 1 and k < 5) or n == 2:
                ion(c, x + dx, y + dy, 1, 0.13)
        for k, (v, name, ink) in enumerate(((more, "solubility", "accent"), (1.0, "product of the activities", GREY))):
            yy = 3.15 - 1.4 * k
            c.path([(x - 1.9, yy - 0.18), (x - 1.9 + 2.6 * v, yy - 0.18), (x - 1.9 + 2.6 * v, yy + 0.18), (x - 1.9, yy + 0.18)], closed=True,
                   color=ink, width=0.8, fill=tint(ink, 0.6))
            c.text((x - 1.9 + 2.6 * v, yy), f"{v:.3f}" if v != 1 else "1", pos="right", gap=3)
            c.text((x - 1.9, yy + 0.45), STRUT + name, pos="right", gap=0)
    c.text((6.73, 0.55), STRUT + "places of the ions: invented", color="mutedtext")
