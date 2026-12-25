"""I2, Chapter 9, fig:hsb-charge. Iron and copper with two charges each."""

from _i2_09 import FIRST, HARD, MIDDLE, SOFT, STRUT, TABLE, halides, ion, page, row, signed

from chb.figlib import FULL, figure


@figure("i2-09-charge-moves-the-class", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two graphs with fluoride and chloride. Left iron: the line of iron 3+ falls from 6.04 to 1.48, the line of iron 2+ from 1.00 to 0.14. Right copper: the line of "
            "copper 2+ falls from 1.80 to 0.20, and copper 1+ has one mark at 3.10 for chloride.")
def charge(c):
    page(c, FULL, 2.2)
    two = ("F", "Cl")
    left = halides(c, 1.0, 0.65, 3.6, 4.4, 0, 6.7, 2, four=two)
    right = halides(c, 7.6, 0.65, 3.6, 4.4, 0, 6.7, 2, four=two)
    second = {k: TABLE["second"]["Fe2+"][k] for k in two}
    one, three = round(second["Cl"] - second["F"], 2), round(FIRST["Fe3+"]["Cl"] - FIRST["Fe3+"]["F"], 2)
    assert (one, three) == (-0.86, -4.56) and set(FIRST["Cu+"]) == {"Cl"}
    row(c, left, "Fe3+", HARD, 1.8, four=two)
    row(c, left, "Fe2+", MIDDLE, 1.8, values=second, four=two)
    row(c, right, "Cu2+", MIDDLE, 1.8, four=two)
    row(c, right, "Cu+", SOFT, 1.8, four=two)
    for at, m, v, step, hue in ((left, "Fe3+", 1.48, signed(three), HARD), (left, "Fe2+", 0.14, signed(one), "#475569"), (right, "Cu2+", 0.2, signed(-1.6), "#475569"),
                                (right, "Cu+", 3.1, "", SOFT)):
        p = at("Cl", v)
        lift = 0.18 if v < 0.3 else 0
        c.label((p[0] + 0.25, p[1] + lift), ion(m) + (rf"\ \ ({step})" if step else ""), pos="right", gap=0, color=hue)
    c.text((3.2, 5.3), STRUT + r"\textbf{iron}", gap=0)
    c.text((9.8, 5.3), STRUT + r"\textbf{copper}", gap=0)
