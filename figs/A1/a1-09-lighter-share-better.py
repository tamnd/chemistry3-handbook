"""A1, Chapter 9, fig:grv-heavy-partner. The error of the balance, carried to 10 mg of the analyte, against the gravimetric factor."""

from _a1_09 import ANALYTE, PRODUCT, STRUT, lines, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.75
BALANCE, ASKED = 0.2, 10.0


def error(f):
    """The solid weighs ASKED/f milligrams, so the error in percent is this."""
    return 100 * BALANCE / (ASKED / f)


POINTS = ((0.1091, "$\\mathrm{K}$ in $\\mathrm{KB(C_6H_5)_4}$", "right"), (0.2032, "$\\mathrm{Ni}$, organic partner", "right"), (0.2474, "$\\mathrm{Cl^-}$ in $\\mathrm{AgCl}$", "left"),
          (0.4116, "$\\mathrm{SO_4^{2-}}$ in $\\mathrm{BaSO_4}$", "right"), (0.6994, "$\\mathrm{Fe}$ in $\\mathrm{Fe_2O_3}$", "right"), (0.7147, "$\\mathrm{Ca}$ in $\\mathrm{CaO}$", "left"))
assert [round(error(f), 1) for f, _, _ in POINTS] == [0.2, 0.4, 0.5, 0.8, 1.4, 1.4]


@figure("a1-09-lighter-share-better", size=(FULL, H), aspect="auto", kind="graph",
        alt="A straight line through the origin: the error in percent grows with the gravimetric factor. Potassium lies at 0.2 percent, nickel at 0.4, chloride at 0.5, sulfate at 0.8, "
            "iron and calcium at 1.4 percent.")
def share(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 1), (0, 2.0), box=(1.3, 1.1, 12.9, 6.0))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(0, 0.5, 1.0, 1.5, 2.0), yticklabels=("0", "0.5", "1.0", "1.5", "2.0"), grid=True)
    c.text((1.4, 6.45), STRUT + "error in 10 mg of the analyte, percent", pos="right", color="mutedtext")
    c.text((7.1, 0.3), STRUT + "gravimetric factor", color="mutedtext")
    f.curve(error, 0, 1, color=ANALYTE, width=1.8)
    for x, t, side in POINTS:
        p = f(x, error(x))
        c.circle(p, 0.12, n=24, fill=PRODUCT if x < 0.15 else ANALYTE, color="white", width=0.8)
        c.text((p[0] + (0.25 if side == "right" else -0.25), p[1] + (-0.16 if side == "right" else 0.18)), STRUT + t, pos=side)
    lines(c, f(0.80, 0)[0], f(0, 0.45)[1], ("a heavy partner,", "much solid, a small error:", "to the left"), color="mutedtext")
