"""P7, Chapter 8, fig:wal-ions-of-one-signal. The sodium for one signal, in a thick and in a thin fibre."""

from _p7 import CATION, STRUT, page, tint
from _p7_08 import E_CHARGE, FAT, FIBRE, N_A, sodium

from chb.figlib import FULL, figure

PER_AREA = 1.5e-2 * 0.088 / E_CHARGE / N_A        # mol/m^2 for 88 mV and 1.5 microfarad per square centimetre
GROW = [PER_AREA * 4 / d for d in (0.5e-3, 1e-6)]  # mmol/L, because the area of a cylinder is 4/d of its volume
assert round(PER_AREA * 1e12 / 1e4, 1) == 1.4 and [f"{g:.1g}" for g in GROW] == ["0.0001", "0.05"]


@figure("p7-08-ions-of-one-signal", size=(FULL, 2.7), kind="drawing",
        alt="Two fibres cut across. The thick one is 0.5 millimetres wide, sodium inside goes from 72 to 72.0001 millimoles per litre in one signal. The thin one "
            "is 1 micrometre wide, there it goes from 72 to 72.05. Under both: 1.4 picomoles for each square centimetre of wall.")
def cost(c):
    page(c, FULL, 2.7)
    for x, r, wide, grow in ((3.5, 1.75, "0.5 mm", GROW[0]), (10.0, 0.55, "1 µm", GROW[1])):
        c.circle((x, 4.6), r, color=FAT, width=2.2, fill=tint(CATION, 0.93))
        for s, t in ((-1, 0), (1, 0)):
            sodium(c, x + s * (r + 1.0), 4.6 + t, 0.15)
            c.arrow((x + s * (r + 0.8), 4.6), (x + s * (r - 0.15), 4.6), color=CATION, width=1.4)
        c.text((x, 2.35), STRUT + wide + " wide")
        digits = 4 if grow < 0.001 else 2
        c.text((x, 1.75), STRUT + rf"$72 \rightarrow {FIBRE['Na'] + grow:.{digits}f}$ mmol/L")
    c.text((3.5, 4.6), STRUT + "thick fibre")
    c.text((10.0, 5.5), STRUT + "thin fibre")
    c.text((6.73, 0.95), STRUT + "In both, 1.4 pmol cross each square centimetre of the wall.")
    c.text((6.73, 0.4), STRUT + "The two circles are not to the same scale.", color="mutedtext")
