"""F2, Chapter 8, fig:dis-lab-solvents. The density of water with more and more salt passes the solvent chlorobenzene (data/F2/solvent-table, and Rogers and Pitzer 1982)."""

from _f2_08 import WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SOLVENTS = (("hexane", 0.659), ("diethyl ether", 0.7134), ("toluene", 0.867), ("ethyl acetate", 0.9003), ("anisole", 0.9956), ("chlorobenzene", 1.1058), ("dichloromethane", 1.3255))
MOL = 5.8443                                                                     # g of salt in 100 g of water for 1 mol in 1 kg
SALT = tuple((k * MOL, d) for k, d in ((0, 0.9982), (1, 1 / 0.963544), (2, 1 / 0.930909), (3, 1 / 0.902565), (4, 1 / 0.877643), (5, 1 / 0.855469)))
(X1, D1), (X2, D2) = SALT[2], SALT[3]
CROSS = X1 + (X2 - X1) * (1.1058 - D1) / (D2 - D1)
assert round(CROSS) == 17 and [round(d, 3) for _, d in SALT] == [0.998, 1.038, 1.074, 1.108, 1.139, 1.169]


@figure("f2-08-lab-solvents", size=(FULL, 3.0), kind="graph",
        alt="Density from 0.6 to 1.4 to the right, salt in the water from 0 to 30 grams upwards. Seven solvents are vertical lines. The curve of the water starts at 1.0, just right of anisole, and leans to the right. "
            "It crosses the line of chlorobenzene at 17 grams and ends at 1.17, far from dichloromethane.")
def lines(c):
    f = ph.Frame(c, (0.6, 1.4), (0, 33), box=(0, 0, 12.6, 4.6))
    f.axes("", "", "", "", xticks=(0.6, 0.8, 1.0, 1.2, 1.4), yticks=(0, 10, 20, 30), xticklabels=("0.6", "0.8", "1.0", "1.2", "1.4"), yticklabels=("0", "10", "20", "30"), grid=False)
    for k, (name, d) in enumerate(SOLVENTS):
        on = name == "chlorobenzene"
        up = 0.62 if name in ("diethyl ether", "ethyl acetate", "chlorobenzene") else 0.05
        c.segment(f(d, 0), f(d, 33) + (0, up), color="series2" if on else "muted", width=1.6 if on else 1.0)
        c.text(f(d, 33) + (0, up), name, pos="above", color="series2" if on else "ink")
    c.path([f(d, s) for s, d in SALT], smooth=True, color=WATER, width=2.2)
    c.circle(f(1.1058, CROSS), 0.14, fill="white", color=WATER, width=1.6)
    c.text(f(1.18, 29), "water with salt", pos="right", color=WATER)
    c.text(f(1.125, CROSS), "17 g: no push", pos="right")
    c.text(f(0.6, 33) + (-0.1, 1.45), "salt in 100 g of water, g", pos="right")
    c.text(f(1.4, 0) + (0, -0.75), "g/mL", pos="left")
