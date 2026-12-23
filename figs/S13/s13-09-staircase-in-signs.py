"""S13, Chapter 9, fig:mos-staircase-in-signs. The strong lines of ten metals on one scale of wavelengths."""

from _s13 import page
from _s13_09 import RED, STRONG, SYMBOL, TEN
from _s13_lines import Scale

from chb.figlib import BACK, FULL, figure


@figure("s13-09-staircase-in-signs", size=(FULL, 3.2), kind="graph",
        alt="Ten rows, one for each metal from calcium to zinc, on one scale of wavelengths from 0.12 to 0.36 nanometres. In each row one line stands at the measured wavelength: Ca 0.337, Ti 0.276, V 0.252, Cr 0.230, Mn 0.211, Fe 0.195, Co 0.180, Ni 0.166, Cu 0.155, Zn 0.145. The lines form a staircase that goes to shorter waves.")
def stairs(c):
    page(c, FULL, 3.2)
    x0, x1, y0, y1, h = 1.7, 2.54 * FULL - 0.3, 1.3, 7.9, 0.66
    scale = Scale(c, (x0, y0, x1, y1), 0.12, 0.36)
    scale.axis([0.12 + 0.04 * k for k in range(7)], "wavelength", "nm", [f"{0.12 + 0.04 * k:.2f}" for k in range(7)])
    for k, z in enumerate(TEN):
        y = y1 - h * (k + 0.5)
        c.segment((x0, y - h / 2), (x1, y - h / 2), color="light", width=0.5, layer=BACK)
        x = scale(STRONG[z])
        c.segment((x, y - 0.27), (x, y + 0.27), color=RED, width=2.4)
        c.label((x + 0.1, y), f"{STRONG[z]:.4f}", pos="right", size="footnotesize", tick=True)
        c.label((x0 - 0.3, y), rf"\mathrm{{{SYMBOL[z]}}}", pos="left")
        c.label((0.3, y), str(z), pos="center", size="footnotesize", tick=True)
    c.text((0.05, y1 + 0.05), "place", pos="above right", gap=0)
