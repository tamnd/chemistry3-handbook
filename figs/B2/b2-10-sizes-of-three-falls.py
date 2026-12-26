"""B2, Chapter 10, fig:rsp-three-falls. What each fall is worth for two electrons."""

from _b2_10 import ELECTRON, F, LADDER, Q, WORTH, Plot, cyt, lines, mol, oxygen, page, rect, say, tint, two
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-sizes-of-three-falls", size=(FULL, H), kind="graph",
        alt="Four bars in kilojoules per mole. Complex I from NADH to Q, 75.3. Complex III from Q to cytochrome c, 34.7. Complex IV from cytochrome "
            "c to oxygen, 110.0. Beside them, paler, Complex II from succinate to Q, 7.7.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.5, 1.65, 13.1, 5.75), (0, 4), (0, 120))
    p.axes((), range(0, 121, 20), "", "kJ/mol for two electrons", grid=True)
    small = 2 * F * (Q - LADDER["fumarate / succinate"][0])
    bars = (("Complex I", "NADH to Q", WORTH["I"], ELECTRON), ("Complex III", r"Q to cyt.\ \textit{c}", WORTH["III"], ELECTRON),
            ("Complex IV", r"cyt.\ \textit{c} to oxygen", WORTH["IV"], ELECTRON), ("Complex II", "succinate to Q", small, "#6B7280"))
    for k, (a, b, v, ink) in enumerate(bars):
        x0, y0 = p.at(k + 0.24, 0)
        x1, y1 = p.at(k + 0.76, v)
        rect(c, x0, y0, x1, y1, tint(ink, 0.6), ink, 1.1)
        say(c, (x0 + x1) / 2, y1 + 0.25, f"{v:.1f}")
        lines(c, p.u(k + 0.5), 1.3, (a, b), line=0.44)
