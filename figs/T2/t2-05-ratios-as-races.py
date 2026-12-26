"""T2, Chapter 5, fig:cnv-ratios-as-races. Re, Pr, Sc and Nu as races of two."""

from _t2 import GREY, HEAT, MOLECULES, MOMENTUM, STILL, WATER, words
from _t2_05 import BACK, D_SUGAR, LIQUID, NU, NU_PIPE, PIPE, PR, SPEED, math, page, rect, tint

from chb.figlib import FULL, figure

SPREAD = LIQUID["lam"] / LIQUID["rho"] / LIQUID["cp"]
ACROSS, EVEN = PIPE / SPEED, PIPE**2 / NU                           # s
PUSH, WARM, SWEET = 1e-6 / NU, 1e-6 / SPREAD, 1e-6 / D_SUGAR        # s for 1 mm
assert round(EVEN / ACROSS, -2) == 20000 and round(WARM / PUSH, 1) == round(PR["water"], 1) == 7.0 and round(SWEET / PUSH, -2) == 1900
assert round(ACROSS, 3) == 0.031 and round(EVEN / 60) == 10 and round(SWEET / 60) == 32
RACES = ((r"$\mathrm{Re}$", "20,000", "the stream goes one width", "0.031 s", WATER, "viscosity evens out one width", "10 min", MOMENTUM, EVEN / ACROSS),
         (r"$\mathrm{Pr}$", "7.0", "push spreads over 1 mm", "1.0 s", MOMENTUM, "heat spreads over 1 mm", "7.0 s", HEAT, PR["water"]),
         (r"$\mathrm{Sc}$", "1900", "push spreads over 1 mm", "1.0 s", MOMENTUM, "sugar spreads over 1 mm", "32 min", MOLECULES, SWEET / PUSH),
         (r"$\mathrm{Nu}$", "121", "the film", "0.21 mm", STILL, "the width of the pipe", "25 mm", GREY, NU_PIPE["water"]))


@figure("t2-05-ratios-as-races", size=(FULL, 3.4), kind="graph",
        alt="Four pairs of bars. In each pair the upper bar is short and the lower one is long, and the steps of the grid are powers of "
            "ten. The pair for Re differs by more than four steps, that for Sc by more than three, Nu by two and Pr by nearly one.")
def views(c):
    page(c, FULL, 3.4)
    x0, step = 5.9, 1.2
    words(c, x0 + 0.5 + 2 * step, 8.25, "each step of the grid is ten times", colour="mutedtext")
    for k in range(5):
        c.segment((x0 + 0.5 + k * step, 0.35), (x0 + 0.5 + k * step, 7.95), color=tint(GREY, 0.65), width=0.5, layer=BACK)
    for i, (sign, value, a, av, ai, b, bv, bi, ratio) in enumerate(RACES):
        y = 7.35 - 1.95 * i
        words(c, 0.75, y - 0.1, sign)
        words(c, 0.75, y - 0.6, value)
        for z, name, v, ink, n in ((y, a, av, ai, 0.5), (y - 0.62, b, bv, bi, 0.5 + step * math.log10(ratio))):
            words(c, x0 - 0.12, z, name, pos="left")
            rect(c, x0, z - 0.2, x0 + n, z + 0.2, colour=ink, fill=ink, k=0.35, width=0.6)
            words(c, x0 + n + 0.1, z, v, pos="right")
        if i < 3:
            c.segment((0.3, y - 1.3), (13.1, y - 1.3), color=tint(GREY, 0.5), width=0.5)
    c.segment((x0, 0.35), (x0, 7.95), color="ink", width=0.9)
