"""I2, Chapter 10, fig:stb-six-constants. log K1 to log K6 of nickel(II) with ammonia, 2 mol/L of an ammonium salt, 30 °C (Bjerrum 1945)."""
from _i2 import page
from _i2_10 import AMMONIA, Frame

from chb.figlib import FULL, figure

H = 2.35


@figure("i2-10-six-constants", size=(FULL, H), aspect="auto", kind="graph",
        alt="Six points that fall from left to right: log K is 2.795 for the first ammonia, then 2.24, 1.73, 1.19, 0.75 and 0.03 for the sixth.")
def six(c):
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 12.9, 5.3, (0.5, 6.5), (0, 3))
    f.axes([1, 2, 3, 4, 5, 6], [0, 1, 2, 3], xname="number of the ammonia that comes")
    c.label((1.5, 5.62), r"\log K_n", pos="right", gap=0)
    logs = AMMONIA["Ni"]
    assert all(a > b for a, b in zip(logs, logs[1:])) and round(10 ** logs[-1], 2) == 1.07
    c.path([f.at(n + 1, v) for n, v in enumerate(logs)], color="#1D4ED8", width=1.0, dash="dashed")
    for n, v in enumerate(logs):
        c.circle(f.at(n + 1, v), 0.1, fill="#1D4ED8", color="#1D4ED8", width=0.8)
        x, y = f.at(n + 1, v)
        c.label((x + 0.2, y + (0.24 if n else 0.02)), ("2.795", "2.24", "1.73", "1.19", "0.75", "0.03")[n], pos="right", gap=0)
