"""I2, Chapter 10, fig:stb-strong-steps. The shares of nickel(II) with 0 to 3 en (Bjerrum 1945, 1 mol/L of a potassium salt, 30 °C)."""
from _i2 import page
from _i2_10 import EN, HUE, Frame, shares, ten

from chb.figlib import FULL, figure

H = 2.6
TOP = {0: (-9.0, 91), 1: (-7.03, 77), 2: (-5.45, 91), 3: (-3.3, 90)}


@figure("i2-10-strong-steps-look-different", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four curves over a lower axis from 10 to the power of minus 10 to minus 2. The hill for one en is 67 percent high and the hill for two "
            "81 percent. They stand almost beside each other.")
def strong(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.0, 5.8, (-10, -2), (0, 100))
    f.axes(range(-10, -1), [0, 25, 50, 75, 100], xname="free en in mol/L", yname="share in percent", xl=[ten(k) for k in range(-10, -1)])
    best = max(shares(EN["Ni"], 10 ** (-8 + 0.002 * k))[2] for k in range(2500))
    assert round(100 * best) == 81
    for n in range(4):
        f.curve(lambda x, n=n: 100 * shares(EN["Ni"], 10 ** x)[n], color=HUE[n], width=1.9)
        c.label(f.at(*TOP[n]), rf"\mathbf{{{n}}}", pos="center", gap=0, color=HUE[n], halo=True)
