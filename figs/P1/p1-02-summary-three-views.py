"""P1, Chapter 2, fig:mol-summary. Three ways to count, in three views: with a scale, with a ruler, with a meter."""

from _p1_02 import MARK, MOLE, VM, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

E = 1.602176634e-19
SALT, GAS, ELECTRONS = 5.00 / MOLE["salt"], 1.00 / VM, 0.0600 * 600 / E
assert (f"{SALT:.4f}", f"{GAS:.4f}", f"{ELECTRONS:.3g}") == ("0.0856", "0.0403", "2.25e+20")
ROWS = (12.4, 7.4, 2.4)                         # the middle of the three rows


@figure("p1-02-summary-three-views", size=(FULL, 3.1), panels=3, kind="three-views",
        alt="Three rows in three views. A scale shows 5.00 g of salt; ions in rows; the mass divided by the molar mass is "
            "0.0856 mol. A box of 10 cm holds 1.00 L of a gas; molecules far apart; the volume divided by the molar "
            "volume is 0.0403 mol. A meter shows 60.0 mA for 600 s; electrons in a wire; the charge divided by the "
            "charge of one electron is 2.25 times ten to the 20.")
def summary(see, do, symbols):
    ch.three_views(see, do, symbols, height=15.2)
    for c in (see, do, symbols):
        for y in (4.95, 9.95):
            c.segment((0, y), (10, y), color="light", width=0.6)
    a, b, d = ROWS
    c = see
    c.path([(1.6, a - 2.0), (8.4, a - 2.0), (8.8, a - 0.3), (1.2, a - 0.3)], closed=True, fill=tint("ink", 0.86), width=0.8)
    c.rounded_rect(1.0, a - 0.3, 9.0, a + 0.05, 0.12, width=0.8, fill=tint("ink", 0.7))
    c.rounded_rect(2.9, a - 1.8, 7.1, a - 0.5, 0.12, width=0.5, fill="white")
    c.text((5, a - 1.15), "5.00 g")
    c.path([(2.8, a + 0.05), (3.9, a + 0.85), (5.0, a + 1.3), (6.1, a + 0.85), (7.2, a + 0.05)], closed=True, fill="white",
           width=0.8)
    s, t = 2.7, 0.8
    x, y = 3.2, b - 1.9
    for pts in ([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], [(x, y + s), (x + s, y + s), (x + s + t, y + s + t), (x + t, y + s + t)],
                [(x + s, y), (x + s + t, y + t), (x + s + t, y + s + t), (x + s, y + s)]):
        c.polygon(pts, fill=tint(MARK, 0.88), width=0.8)
    c.text((x + s / 2, y + s / 2), "1.00 L")
    c.text((x + s + t + 0.2, y + s / 2 + 0.4), "10 cm", pos="right", gap=0)
    c.rounded_rect(1.0, d - 1.7, 5.4, d + 1.7, 0.3, width=0.8, fill=tint("ink", 0.8))
    c.rounded_rect(1.4, d + 0.1, 5.0, d + 1.3, 0.1, width=0.5, fill="white")
    c.text((3.2, d + 0.7), "60.0 mA")
    c.circle((3.2, d - 0.8), 0.55, width=0.8, fill="white")
    c.segment((3.2, d - 0.8), (3.5, d - 0.4), width=1.2)
    c.circle((7.7, d), 1.35, width=0.9, fill="white")
    c.segment((7.7, d), (7.7, d + 0.95), width=1.0)
    c.segment((7.7, d), (8.3, d), width=1.4)
    c.text((7.7, d - 1.9), "600 s")
    c = do
    for i in range(6):
        for j in range(3):
            symbol, r = ("Na", 0.45) if (i + j) % 2 else ("Cl", 0.7)
            ch.atom(c, (1.95 + 1.22 * i, a - 1.22 + 1.22 * j), symbol, r=r, show="mark")
    ch.fill(c, ch.box(c, 1.2, b - 1.9, 8.8, b + 1.9), {"N2": 5}, r=0.42, seed=5)
    c.polygon([(0.6, d - 0.95), (9.4, d - 0.95), (9.4, d + 0.95), (0.6, d + 0.95)], fill=tint("ink", 0.86), width=0.8)
    for i in range(4):
        x = 1.6 + 2.1 * i
        c.circle((x, d), 0.56, width=0.9, fill="white", color=MARK)
        c.label((x, d), "\\mathrm{e}^-", pos="center", color=MARK, gap=0)
        c.arrow((x + 0.66, d), (x + 1.42, d), color=MARK, width=1.1)
    c = symbols
    for y, first, second in ((a, "n = \\frac{m}{M}", "0.0856\\ \\mathrm{mol}"), (b, "n = \\frac{V}{V_\\mathrm{m}}", "0.0403\\ \\mathrm{mol}"),
                             (d, "N = \\frac{I\\,t}{e}", "2.25\\times 10^{20}")):
        c.label((5, y + 0.85), first, pos="center")
        c.label((5, y - 1.25), second, pos="center")
