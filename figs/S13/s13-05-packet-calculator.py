"""S13, Chapter 5, fig:fla-packet-calculator. The energy of one packet of light against its wavelength: 1240 divided by the
wavelength. The still picture of interactive/packet-calculator, with five lines of Section 5.2."""

from _s13_05 import packet
from _s13_lines import colour

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
POINTS = ((404.66, "mercury"), (486.13, "hydrogen"), (546.07, "mercury"), (589.0, "sodium"), (670.78, "lithium"))


@figure("s13-05-packet-calculator", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="A curve that falls from 3.18 electronvolts at 390 nanometres to 1.72 at 720. Its colour goes from violet to red. Five points stand on it: 405 nanometres with 3.06, 486 with 2.55, 546 with 2.27, 589 with 2.11 and 671 with 1.85 electronvolts.")
def curve(c):
    ph.plot_frame(c, 380, 730, 1.5, 3.3, r"\lambda", "E", "nm", "eV", xticks=range(400, 701, 50), yticks=(1.5, 2.0, 2.5, 3.0))
    n = 66
    for k in range(n):
        a, b = 390 + 5 * k, 390 + 5 * (k + 1)
        c.path([(a, packet(a)), (b, packet(b))], color=colour((a + b) / 2), width=3.2)
    for nm, name in POINTS:
        c.point((nm, packet(nm)), color="ink", r=2.0)
        c.label((nm, packet(nm)), rf"{packet(nm):.2f}\,\mathrm{{eV}}", pos="above right", gap=3, size="footnotesize")
