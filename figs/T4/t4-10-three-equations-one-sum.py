"""T4, Chapter 10, fig:ole-three-equations-one-sum. Three equations, one below the other, and what is left when equal things are struck out."""

from _t4_10 import CHLOR, COPPER, FULL, GOOD, GREY, NEW, OXY, RIGHT, WATER, arrow, f, figure, page, tint, words

H = 2.75
PD, PDCL, CU, CUCL, ACID = ("Pd", GREY), ("PdCl2", NEW), ("2CuCl", "#8F5B00"), ("2CuCl2", COPPER), ("2HCl", CHLOR)
ROWS = [([("C2H4", None), PDCL, ("H2O", WATER)], [("CH3CHO", None), PD, ACID]), ([PD, CUCL], [PDCL, CU]), ([CU, ("½O2", None), ACID], [CUCL, ("H2O", WATER)])]
left, right = [k for a, _ in ROWS for k, ink in a if ink], [k for _, b in ROWS for k, ink in b if ink]
assert sorted(left) == sorted(right)


@figure("t4-10-three-equations-one-sum", size=(FULL, H), kind="drawing",
        alt="Three equations. Ethene, palladium chloride and water give ethanal, palladium and hydrogen chloride. Palladium and copper chloride give "
            "palladium chloride and copper with one chloride. This copper, oxygen and hydrogen chloride give copper chloride and water. Equal things are "
            "struck out. Below the line stands ethene and half an oxygen give ethanal.")
def views(c):
    page(c, FULL, H)
    for k, (a, b) in enumerate(ROWS):
        y = 6.25 - 1.3 * k
        words(c, 0.45, y, f"{k + 1}")
        for some, x0 in ((a, 1.7), (b, 8.05)):
            for j, (name, ink) in enumerate(some):
                x = x0 + 1.95 * j
                c.text((x, y), r"$\frac{1}{2}\mathrm{O_2}$" if name == "½O2" else f(name), pos="center", color=ink or "ink", gap=0)
                if ink:
                    c.segment((x - 0.62, y - 0.3), (x + 0.62, y + 0.3), color=ink, width=1.5)
                if j:
                    c.text((x - 0.98, y), "$+$", pos="center", gap=0)
        arrow(c, [(6.55, y), (7.1, y)], colour="ink")
    c.segment((0.3, 2.75), (13.1, 2.75), color="ink", width=1.1)
    y = 1.75
    c.rounded_rect(0.95, y - 0.6, 9.1, y + 0.6, 0.12, fill=tint(GOOD, 0.9), color=RIGHT, width=1.1)
    c.text((1.7, y), f("C2H4"), pos="center", gap=0)
    c.text((3.65, y), r"$\frac{1}{2}\mathrm{O_2}$", pos="center", gap=0)
    c.text((2.67, y), "$+$", pos="center", gap=0)
    arrow(c, [(6.55, y), (7.1, y)], colour="ink")
    c.text((8.05, y), f("CH3CHO"), pos="center", gap=0)
    words(c, 9.4, y, "what is left", pos="right", colour=RIGHT)
    assert OXY
