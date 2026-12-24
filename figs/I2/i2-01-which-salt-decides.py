"""I2, Chapter 1, fig:wer-which. Seven salts with the ions of the chain, of the bracket, and the measured value."""

from _i2_01 import bracket_ions, f, page, readings, value

from chb.figlib import FULL, figure
from chb.figlib import table as tb

COLOURS = "real"


@figure("i2-01-which-salt-decides", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A table of seven salts with the ions of the chain, the ions of the bracket and the measured conductivity. The two theories agree on "
            "four: the yellow bromide 4 and 4, 426.9; the rose bromide 4 and 4, 412.9; the purple bromide 3 and 3, 257.6; the carbonate "
            "bromide 2 and 2, 106.0. They disagree on three marked rows: three ammonia and three nitrite, chain 2 or 3, bracket none, 7.43; "
            "the platinum salts with two ammonia, chain 2 or 3, bracket none, 3.52 and 1.17.")
def which_salt_decides(c):
    page(c, FULL, 2.6)
    start = readings()[1]
    assert [bracket_ions(3, 3, 6), bracket_ions(3, 3, 5, 1), bracket_ions(3, 3, 5), bracket_ions(3, 3, 3), bracket_ions(4, 4, 2)] == [4, 4, 3, 0, 0]
    rows = [["[Co(NH3)6]Br3", "4", "4", value("Luteokobaltbromid"), ""], ["[Co(NH3)5(H2O)]Br3", "4", "4", value("Roseokobaltbromid"), ""],
            ["[CoBr(NH3)5]Br2", "3", "3", value("Bromopurpureokobaltbromid"), ""],
            ["[Co(CO3)(NH3)4]Br", "2", "2", value("Karbonatotetraminkobaltbromid"), ""],
            ["[Co(NO2)3(NH3)3]", "2 or 3", "none", value("Hexaminkobaltnitrit", 500), " in 500 litres"],
            ["[PtCl4(NH3)2]", "2 or 3", "none", start["Platiniamminchlorid"][0][1], " at the start"],
            ["[PtCl2(NH3)2]", "2 or 3", "none", start["Platosemidiamminchlorid"][0][1], " at the start"]]
    cells = [[f(a), b, d, (f"{v:.2f}" if v < 10 else f"{v:.1f}") + w, "decides" if b != d else ""] for a, b, d, v, w in rows]
    t = tb.Table(c, cells, head=["salt", "ions, chain", "ions, bracket", r"measured $\mu$", ""], height=0.76, widths=[3.5, 2.1, 2.3, 3.5, 1.6],
                 at=(0.2, 6.35), align=["left", "center", "center", "left", "left"])
    t.tint(row=(4, 6), color="#B45309", k=0.82)
