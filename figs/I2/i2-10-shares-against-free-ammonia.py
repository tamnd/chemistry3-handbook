"""I2, Chapter 10, fig:stb-shares. The shares of nickel(II) with 0 to 6 ammonia against the free ammonia, from the six constants of Bjerrum
1945 (2 mol/L of an ammonium salt, 30 °C). The moving figure is interactive/shares-against-free-ammonia, with four metals."""
from _i2 import page
from _i2_10 import AMMONIA, HUE, Frame, shares, ten

from chb.figlib import FULL, figure

H = 3.0
TOP = {0: (-4.6, 100), 1: (-3.27, 57), 2: (-2.62, 52), 3: (-2.0, 52), 4: (-1.3, 52), 5: (-0.33, 57), 6: (0.75, 91)}


@figure("i2-10-shares-against-free-ammonia", size=(FULL, H), aspect="auto", kind="graph", interactive="shares-against-free-ammonia",
        alt="Seven curves over a lower axis from 10 to the power of minus 5 to 10. The curve for no ammonia falls from 100 percent on the left. Then "
            "come five overlapping hills for one to five ammonia, each about 45 to 52 percent high. The curve for six climbs on the right.")
def curves(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.1, 6.7, (-5, 1), (0, 100))
    f.axes(range(-5, 2), [0, 20, 40, 60, 80, 100], xname="free ammonia in mol/L", yname="share in percent", xl=[ten(k) if k != 1 else "10" for k in range(-5, 2)])
    logs = AMMONIA["Ni"]
    at_one = shares(logs, 1.0)
    assert round(100 * at_one[6]) == 47 and round(100 * at_one[5]) == 44
    for n in range(7):
        f.curve(lambda x, n=n: 100 * shares(logs, 10 ** x)[n], color=HUE[n], width=1.9)
        c.label(f.at(*TOP[n]), rf"\mathbf{{{n}}}", pos="center", gap=0, color=HUE[n], halo=n == 6)
