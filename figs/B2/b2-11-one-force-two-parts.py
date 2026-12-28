"""B2, Chapter 11, fig:mtc-one-force. Voltage and pH on one axis, for three walls."""

from _b2_11 import ELECTRON, MV25, MV37, PROTON, SMALL, Plot, page, rect, say, tint
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-11-one-force-two-parts", size=(FULL, H), kind="graph",
        alt="Three bars that lie on their sides, on an axis in millivolts from 0 to 250. The mitochondrion has 150 of voltage and 31 of pH, together "
            "181. The acid bath has no voltage and 237 of pH. The leaf in the light, a model, has 30 of voltage and 148 of pH, together 178.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (3.6, 1.45, 12.9, 6.1), (0, 250), (0, 3))
    p.axes(range(0, 251, 50), (), "millivolts", "")
    rows = (("mitochondrion", "at work, 37 °C", 150.0, 0.5 * MV37),
            ("acid bath", "pH 4 and 8, 25 °C", 0.0, 4 * MV25), ("leaf in the light", "a model, 25 °C", 30.0, 2.5 * MV25))
    for k, (name, sub, volt, crowd) in enumerate(rows):
        y0, y1 = p.v(2.24 - k), p.v(2.78 - k)
        y = (y0 + y1) / 2
        say(c, 3.4, y + 0.22, name, "left")
        say(c, 3.4, y - 0.24, sub, "left", "mutedtext", SMALL)
        if volt:
            rect(c, p.u(0), y0, p.u(volt), y1, tint(ELECTRON, 0.6), ELECTRON, 1.1)
            say(c, p.u(volt / 2), y, f"{volt:.0f}")
        rect(c, p.u(volt), y0, p.u(volt + crowd), y1, tint(PROTON, 0.55), PROTON, 1.1)
        say(c, p.u(volt + crowd / 2), y, f"{crowd:.0f}")
        say(c, p.u(volt + crowd) + 0.15, y, r"\textbf{" + f"{volt + crowd:.0f}" + "}", "right")
    rect(c, 4.6, 6.4, 5.0, 6.7, tint(ELECTRON, 0.6), ELECTRON, 1.0)
    say(c, 5.15, 6.55, "from the voltage", "right", ELECTRON)
    rect(c, 8.6, 6.4, 9.0, 6.7, tint(PROTON, 0.55), PROTON, 1.0)
    say(c, 9.15, 6.55, "from the pH", "right", PROTON)
