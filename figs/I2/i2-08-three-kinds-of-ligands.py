"""I2, Chapter 8, fig:mlo-three-kinds. Three ligands on one scale: a donor, one with nothing beside the bond, and an acceptor."""

from _i2_04 import digits
from _i2_08 import AIMS, BETWEEN, CM, KINDS, flight, page, span
from chb.figlib import FULL, figure


@figure("i2-08-three-kinds-of-ligands", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Three columns on one scale with the zero at the five clouds before the overlap, for chromium(III). Fluoride, a donor: t2g at plus 8000, e g star at 24,600, gap 16,600. Ammonia, nothing beside the bond: t2g at 0, e g star at 21,540, "
            "gap 21,540. Cyanide, an acceptor: t2g at minus 3720, e g star at 22,590, gap 26,310.")
def three_kinds_of_ligands(c):
    page(c, FULL, 3.0)
    y, k = 2.35, 4.4 / 24600
    c.segment((0.9, y), (13.0, y), color="muted", width=0.8, dash="dashed")
    c.text((0.8, y), "0", pos="left", gap=0, color="muted")
    for x, key, name, kind, say in ((2.7, "F-", r"$\mathrm{F^-}$", "donor", "donor"), (7.1, "NH3", r"$\mathrm{NH_3}$", "none", "neither"), (11.3, "CN-", r"$\mathrm{CN^-}$", "acceptor", "acceptor")):
        s, p = CM[key]
        top, low = y + k * 3 * s, y + k * 4 * p
        flight(c, x, top, 2, AIMS)
        flight(c, x, low, 3, BETWEEN)
        c.text((x + 0.65, top), "$" + digits(3 * s).replace(",", "{,}") + "$", pos="right", gap=0, color=AIMS)
        c.text((x + 0.9, low + (0.0 if p else 0.28)), "$" + digits(4 * p).replace(",", "{,}") + "$", pos="right", gap=0, color=BETWEEN)
        span(c, x - 1.0, low, top)
        c.text((x - 1.1, (low + top) / 2), digits(3 * s - 4 * p), pos="left", gap=0)
        c.text((x, 0.85), r"\strut " + name, gap=0)
        c.text((x, 0.35), r"\strut " + say, gap=0, color=KINDS[kind])
