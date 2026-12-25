"""I2, Chapter 10, fig:stb-mean-climbs. The mean number of ammonia on four metal ions against the free ammonia (Bjerrum 1931 and 1945)."""
from _i2 import page
from _i2_10 import AMMONIA, FULLNAME, METALS, Frame, mean, ten

from chb.figlib import FULL, figure

H = 2.8
WHERE = {"Cu": (-4.75, 1.75), "Zn": (-3.62, 0.18), "Ni": (-0.62, 5.62), "Co": (-0.02, 4.15)}
DASH = {"Cu": "solid", "Zn": "dashed", "Ni": "solid", "Co": "solid"}


@figure("i2-10-mean-number-climbs", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four curves that climb from left to right without steps. Copper climbs first and stays at four for a while. Nickel, cobalt and zinc "
            "follow a hundredfold later. Nickel comes near six, zinc stops at four.")
def climb(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 12.6, 6.3, (-6, 0.5), (0, 6))
    f.axes(range(-6, 1), range(7), xname="free ammonia in mol/L", yname="ammonia on one ion, in the mean", xl=[ten(k) for k in range(-6, 1)])
    for m, logs in AMMONIA.items():
        f.curve(lambda x, logs=logs: mean(logs, 10 ** x), color=METALS[m], width=2.0, dash=DASH[m])
        c.text(f.at(*WHERE[m]), FULLNAME[m], pos="center", gap=0, color=METALS[m], halo=True)
