"""T4, Chapter 11, fig:btx-boil-and-melt. Melting and boiling points of the three xylenes on one scale (linstrom2026)."""

from _t4_11 import BACK, BOIL, ENERGY, MASS, MELT, META, ORTHO, PARA, dot, f, figure, page, tint, words

H, W = 2.75, 4.92


@figure("t4-11-boil-and-melt", size=(W, H), kind="graph", aspect="auto",
        alt="Three bars on a scale from minus 60 to 160 degrees Celsius. Ortho-xylene melts at minus 25.4 and boils at 143.9, meta-xylene melts at minus 48 and boils at 139.2, para-xylene melts at 13.2 and "
            "boils at 138.3. The left ends lie far apart, the right ends almost under each other.")
def draw(c):
    page(c, W, H)
    x = lambda t: 2.6 + 9.3 * (t + 60) / 220                                                # noqa: E731
    for t in range(-50, 151, 50):
        c.segment((x(t), 1.45), (x(t), 5.5), color="light", width=0.7, layer=BACK)
        c.segment((x(t), 1.37), (x(t), 1.45), width=0.8)
        words(c, x(t), 1.1, f"${t}$" if t < 0 else str(t))
    c.segment((x(-60), 1.45), (x(160), 1.45), width=1.0)
    words(c, x(50), 0.45, "temperature in degrees Celsius")
    words(c, x(-20), 6.15, "melts", colour=MASS)
    words(c, x(140), 6.15, "boils", colour=ENERGY)
    for y, k, ink in ((4.85, "ortho", ORTHO), (3.5, "meta", META), (2.15, "para", PARA)):
        a, b = x(MELT[k]), x(BOIL[k])
        c.polygon([(a, y - 0.13), (b, y - 0.13), (b, y + 0.13), (a, y + 0.13)], fill=tint(ink, 0.6), color=ink, width=0.8)
        dot(c, a, y, colour=MASS, r=3.4)
        dot(c, b, y, colour=ENERGY, r=3.4)
        words(c, 2.05, y, k, pos="left", colour=ink)
        words(c, a, y + 0.42, f"${MELT[k]:g}$")
        words(c, b, y + 0.42, f"{BOIL[k]:g}")
