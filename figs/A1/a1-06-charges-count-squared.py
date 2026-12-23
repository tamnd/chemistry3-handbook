"""A1, Chapter 6, fig:act-squared. Tiles for ions with one, two and three charges."""

from _a1_06 import ONE, STRUT, THREE, TWO, ion, page, tint

from chb.figlib import FULL, figure


@figure("a1-06-charges-count-squared", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three squares made of tiles. An ion with one charge has one tile, an ion with two charges two rows of two, an ion with three charges three rows of three: "
            "one, four and nine.")
def tiles(c):
    page(c, FULL, 2.2)
    s, low = 0.82, 1.35
    for x0, z, ink, name in ((1.9, 1, ONE, r"$\mathrm{Na^+}$"), (5.3, 2, TWO, r"$\mathrm{Ca^{2+}}$"), (9.6, 3, THREE, r"$\mathrm{Fe^{3+}}$")):
        for a in range(z):
            for b in range(z):
                c.path([(x0 + s * a, low + s * b), (x0 + s * a + s - 0.08, low + s * b), (x0 + s * a + s - 0.08, low + s * b + s - 0.08), (x0 + s * a, low + s * b + s - 0.08)],
                       closed=True, color=ink, width=1.0, fill=tint(ink, 0.7))
        m = x0 + z * s / 2 - 0.04
        ion(c, m, low + z * s + 0.45, z, 0.3, width=1.2)
        c.text((m + 0.4, low + z * s + 0.45), name, pos="right", color=ink)
        c.text((m, 0.95), STRUT + f"brings {z}", color="mutedtext")
        c.text((m, 0.4), rf"${z} \times {z} = {z * z}$", color=ink)
        c.text((x0 - 0.15, low + z * s / 2 - 0.04), STRUT + f"comes {z} times" if z > 1 else STRUT + "comes once", pos="left", color="mutedtext")
