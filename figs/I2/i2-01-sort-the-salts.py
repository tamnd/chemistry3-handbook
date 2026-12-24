"""I2, Chapter 1, fig:wer-sort. Six known salts give the groups, and one place is free. The moving figure is interactive/sort-the-salts."""

from _i2_01 import COBALT, PLATINUM, bands, group, needle_axis, page, rows, value

from chb.figlib import FULL, figure

COLOURS = "real"


def known():
    return (("[Co(NO2)3(NH3)3]", value("Hexaminkobaltnitrit", 500), ", 500 litres", COBALT), ("K[Co(NO2)4(NH3)2]", value("Erdmannsches Salz"), "", COBALT),
            ("[Co(CO3)(NH3)4]Br", value("Karbonatotetraminkobaltbromid"), "", COBALT), ("K2[PtCl4]", value("Kaliumplatochlorid"), "", PLATINUM),
            ("[Co(NH3)6]Br3", value("Luteokobaltbromid"), "", COBALT), ("[Pt(NH3)6]Cl4", value("Chlorid der Base von Drechsel"), "", PLATINUM))


@figure("i2-01-sort-the-salts", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="The axis of the molar conductivity with six known salts, which give the groups with no, two, three, four and five ions. An empty "
            "ring with a question mark stands above the axis: here the reader puts one more salt.")
def sort_the_salts(c):
    page(c, FULL, 2.45)
    at = needle_axis(c, 0.5, 13.0, 1.15, hi=560)
    bands(c, at, 1.16, 5.4)
    data = known()
    assert [group(v) for _, v, _, _ in data] == [0, 2, 2, 3, 4, 5]
    rows(c, at, data, 5.05, step=0.52)
    p = (at(180), 1.65)
    c.circle(p, 0.24, fill="white", color="#BE123C", width=1.4)
    c.text(p, r"\textbf{?}", color="#BE123C", gap=0)
    c.text((p[0] + 0.35, p[1]), "your salt: which group?", pos="right", gap=0, color="#BE123C")
