"""P5, Chapter 8, fig:fcp-two-rows. The bands near 560 nm, sorted into the row from v'' = 0 and the row from v'' = 1."""

from _p5_08 import FULL, JUMP, SHAKE, Frame, W, above, axes, figure, page, say, says
from _p5_iodine import bands, seen

H = 3.2


@figure("p5-08-two-rows", size=(FULL, H), kind="spectrum",
        alt="The measured spectrum near 560 nanometres. Above the curve a comb with teeth at the tall bands, with the numbers 18 to 24. Below the curve a second comb with teeth at the smaller bands between them, with the numbers 19 to 26. Both combs have nearly the same distance of the teeth.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (1e7 / 572.5, 1e7 / 547), (-1.35, 4.9), (0.5, 1.35, 13.1, 7.0))
    nm, s = seen(546.9, 572.6)
    c.path([f(1e7 / a, 1e18 * b) for a, b in zip(nm[::-1], s[::-1], strict=True)], width=1.0)
    axes(c, f, (17500, 17600, 17700, 17800, 17900, 18000, 18100, 18200), left=False)
    above(c, f, (570, 565, 560, 555, 550))
    for lower, colour, line, dash in ((0, JUMP, 4.35, "solid"), (1, SHAKE, -0.35, "dashed")):
        row = [(v, k, h) for v, (k, h) in bands(lower, True).items() if f.xr[0] < k < f.xr[1]]
        c.segment(f(row[0][1], line), f(row[-1][1], line), color=colour, width=1.2)
        for v, k, h in row:
            c.segment(f(k, line), f(k, 1e18 * h + (0.1 if lower == 0 else -0.1)), color=colour, width=0.8, dash=dash)
            if lower == 0:
                p = f(k, line) + (0.09, -0.24)
                say(c, *p, str(v), color=colour)
            else:
                say(c, *(f(k, line) + (0, -0.28)), str(v), pos="center", color=colour)
    say(c, 0.6, float(f(0, 4.35)[1]), "from", color=JUMP)
    say(c, 0.6, float(f(0, 4.35)[1]) - 0.42, "$v'' = 0$", color=JUMP)
    say(c, 13.1, float(f(0, -0.35)[1]) - 0.75, "the row from $v'' = 1$, with the number $v'$", pos="left", color=SHAKE)
    say(c, 0.5, 0.35, "wavenumber in cm⁻¹", color="mutedtext")
    says(c, W - 0.36, 0.35, "measured at 295 K")
