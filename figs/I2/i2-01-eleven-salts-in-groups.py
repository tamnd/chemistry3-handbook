"""I2, Chapter 1, fig:wer-eleven. Eleven salts of cobalt and platinum on the axis of the needle."""

from _i2_01 import COBALT, PLATINUM, bands, group, needle_axis, page, readings, rows, value

from chb.figlib import FULL, figure

COLOURS = "real"
WALDEN = 256.8                      # K2[PtCl6] in 1024 litres, from Walden, on page 55 of the paper
START = readings()[1]


def salts():
    return (("cis-[PtCl2(NH3)2]", START["Platosemidiamminchlorid"][0][1], ", start", PLATINUM),
            ("trans-[PtCl4(NH3)2]", START["Platiniamminchlorid"][0][1], ", start", PLATINUM),
            ("[Co(NO2)3(NH3)3]", value("Hexaminkobaltnitrit", 500), ", 500 litres", COBALT),
            ("K[Co(NO2)4(NH3)2]", value("Erdmannsches Salz"), "", COBALT), ("[Co(CO3)(NH3)4]Br", value("Karbonatotetraminkobaltbromid"), "", COBALT),
            ("K2[PtCl6]", WALDEN, "", PLATINUM), ("[CoBr(NH3)5]Br2", value("Bromopurpureokobaltbromid"), "", COBALT),
            ("[Pt(NH3)4]Cl2", value("Platodiamminchlorid"), "", PLATINUM), ("[Co(NH3)5(H2O)]Br3", value("Roseokobaltbromid"), "", COBALT),
            ("[Co(NH3)6]Br3", value("Luteokobaltbromid"), "", COBALT), ("[Pt(NH3)6]Cl4", value("Chlorid der Base von Drechsel"), "", PLATINUM))


@figure("i2-01-eleven-salts-in-groups", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="An axis of the molar conductivity from 0 to 550 with eleven dots in five groups. Near zero: two platinum salts and the "
            "cobalt salt with three ammonia and three nitrite. Near 100: two salts with two ions. Near 257: three salts with three ions. Near "
            "420: two salts with four ions. At 523: one salt with five ions. Between the groups are wide gaps.")
def eleven_salts_in_groups(c):
    page(c, FULL, 3.2)
    at = needle_axis(c, 0.5, 13.0, 1.15, hi=560)
    bands(c, at, 1.16, 7.35)
    data = salts()
    assert [group(v) for _, v, _, _ in data] == [0, 0, 0, 2, 2, 3, 3, 3, 4, 4, 5]
    rows(c, at, data, 7.0, step=0.56)
