"""P1, Chapter 5, fig:lin-lines-over-levels. The four visible lines of hydrogen, and under them the levels with the jump
that gives each line. Energies in eV; each arrow stands under its line, and its length is the energy of the packet."""

from _p1_05 import AIR, BALMER, CODES, HC, Strip, colour, level

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

JUMPS = {3: 656.28, 4: 486.13, 5: 434.05, 6: 410.17}
for _n, _w in JUMPS.items():
    assert abs(level(_n) - level(2) - HC / (_w * AIR)) < 0.0006
assert tuple(JUMPS.values()) == BALMER


@figure("p1-05-lines-over-levels", size=(FULL, 3.3), kind="spectrum",
        alt="Above, the spectrum of hydrogen with lines at 656, 486, 434 and 410 nanometres. Below, the levels 2 to 6 of "
            "hydrogen at minus 3.400, minus 1.511, minus 0.850, minus 0.544 and minus 0.378 electronvolts. Under each line "
            "an arrow goes from one of the levels 3, 4, 5 and 6 down to the level 2. The longest arrow belongs to violet.")
def lines_over_levels(c):
    k = 1.35

    def y(n):
        return k * (level(n) + 3.4)

    s = Strip(c, 1.0, 11.4, 5.5, 6.3, lo=385, hi=680).ground().lines(CODES["H"], width=2.0)
    for n in range(2, 7):
        c.segment((1.0, y(n)), (11.4, y(n)), color="ink", width=1.6 if n == 2 else 0.9)
        dy = {5: -0.02, 6: 0.1}.get(n, 0)
        c.label((11.4, y(n) + dy), f"n = {n}" if n < 4 else str(n), pos="right", gap=5, size="footnotesize")
        c.text((1.0, y(n) + dy), f"{level(n):.3f}".replace("-", "−"), pos="left", gap=5, size="footnotesize")
    c.text((1.0, 5.1), "energy in eV", pos="left", gap=5, size="footnotesize")
    for n, w in JUMPS.items():
        x, col = s.x(w), colour(w, 0.95)
        c.segment((x, 5.45), (x, y(n)), color=col, width=0.8, dash="dashed")
        c.arrow((x, y(n)), (x, 0.05), color=col, width=2.0)
        side = "left" if n in (3, 6) else "right"
        c.text((x, 1.25), f"{HC / (w * AIR):.3f}", pos=side, gap=4, size="footnotesize")
        c.text((x, 6.3), f"{w:.0f}", pos="above", gap=3, size="footnotesize")
    c.text((1.0, 5.9), "nm", pos="left", gap=5, size="footnotesize")
