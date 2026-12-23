"""P3, Chapter 2, fig:acc-battery. The account of an AA cell in a torch over 25 hours (energizer2018; the heat is a guess)."""

from _p3 import STRUT, page, tint
from _p3_border import balance, border, crossing
from _p3_02 import STEEL

from chb.figlib import FULL, figure

W, H = FULL, 2.1
WORK_KJ = -1.2 * 0.1 * 25 * 3600 / 1000
assert round(WORK_KJ, 1) == -10.8
balance([WORK_KJ, -1.2], -12.0, tolerance=0.01)


@figure("p3-02-battery-account", size=(W, H), kind="drawing",
        alt="A dashed border around an AA cell. A broad arrow of work, minus 10.8 kilojoules, goes out to a lamp on the right. A thin arrow of heat, minus 1.2 kilojoules, goes out on the left. The stock of the "
            "cell falls by 12.0 kilojoules.")
def battery(c):
    page(c, W, H)
    s = border(c, 6.3, 2.5, 4.0, 2.6, name="an AA cell", stock="")
    c.rounded_rect(4.9, 2.55, 7.5, 3.35, 0.1, color=STEEL, width=1.0, fill=tint(STEEL, 0.6))
    c.polygon([(7.5, 2.78), (7.68, 2.78), (7.68, 3.12), (7.5, 3.12)], fill=STEEL, color=STEEL, width=0.6)
    c.text((5.2, 2.95), "$-$")
    c.text((7.2, 2.95), "$+$")
    c.text((6.3, 1.8), r"$\Delta U = -12.0$ kJ")
    crossing(c, s, "right", "work", WORK_KJ, unit="kJ", digits=1, length=2.4, full=12)
    crossing(c, s, "left", "heat", -1.2, unit="kJ", digits=1, length=2.4, full=12)
    c.circle((11.7, 2.5), 0.62, color="#CA8A04", width=1.4, fill=tint("#FACC15", 0.5))
    c.path([(11.45, 2.3), (11.55, 2.7), (11.7, 2.35), (11.85, 2.7), (11.95, 2.3)], color="#92400E", width=0.9)
    c.text((11.7, 1.45), STRUT + "the lamp")
    c.text((1.05, 2.5), STRUT + "the air")
