"""I2, Chapter 10, fig:stb-k-and-beta. The steps K1, K2, K3 from floor to floor, and beta1, beta2, beta3 from the ground floor. The heights
are the logarithms of nickel(II) with ammonia, so the arrows add up as drawn."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA

from chb.figlib import FULL, figure

H = 2.6


@figure("i2-10-k-and-beta", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four floors, Ni, NiL, NiL2 and NiL3. Three arrows K1, K2 and K3 go from each floor to the next. Beside them three arrows beta1, beta2 "
            "and beta3 all start at the ground floor and end at the first, second and third floor.")
def sums(c):
    page(c, FULL, H)
    up = [0]
    for v in AMMONIA["Ni"][:3]:
        up.append(up[-1] + v)
    assert round(up[3], 2) == 6.76 or abs(up[3] - 6.765) < 1e-9
    y = [0.75 + 0.76 * v for v in up]
    for k, v in enumerate(y):
        c.segment((2.0, v), (12.9, v), color="#475569", width=1.4)
        name = r"\mathrm{Ni^{2+}}" if k == 0 else rf"\mathrm{{NiL{'' if k == 1 else '_' + str(k)}^{{2+}}}}"
        c.label((1.85, v), name, pos="left", gap=0)
    c.text((4.4, 6.25), STRUT + "step by step", gap=0, color="#1D4ED8")
    c.text((9.7, 6.25), STRUT + "from the ground floor", gap=0, color="#0F6868")
    for k in range(3):
        c.arrow((4.4, y[k] + 0.03), (4.4, y[k + 1] - 0.03), color="#1D4ED8", width=2.0)
        c.label((4.65, (y[k] + y[k + 1]) / 2), rf"K_{k + 1}", pos="right", gap=0, color="#1D4ED8")
        x = 8.0 + 1.6 * k
        c.arrow((x, y[0] + 0.03), (x, y[k + 1] - 0.03), color="#0F6868", width=2.0)
        c.label((x + 0.2, y[0] + 0.62), rf"\beta_{k + 1}", pos="right", gap=0, color="#0F6868")
