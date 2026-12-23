"""P4, Chapter 9, fig:alo-light-from-the-walls. The idea of 1919 and two tests: portions of light on one square metre in one second."""

from _p4_09 import COOL, FULL, GREY, HOT, INK, KB, R, SMALL, bar, blob, boxed, math, page, text, tint

from chb.figlib import figure

H = 2.75
C, PLANCK = 299792458.0, 6.62607015e-34


def portions(kelvin, nm):
    """Portions of light with a wavelength below nm that a glowing body sends from one square metre in a second."""
    x0 = PLANCK * C / (nm * 1e-9 * KB * kelvin)
    n, h = 4000, 60 / 4000
    s = sum(((x0 + (i + 0.5) * h) ** 2 / (math.exp(x0 + (i + 0.5) * h) - 1)) * h for i in range(n))
    return 2 * math.pi / C ** 2 * (KB * kelvin / PLANCK) ** 3 * s


WALLS = portions(298.15, 1155)
SUN = portions(5772, 1155) * (6.957e8 / 1.495978707e11) ** 2
assert (f"{WALLS:.1e}", f"{SUN:.1e}") == ("2.2e+07", "3.5e+21")
CATCH = 4 * WALLS * 0.35e-18                               # portions that one molecule catches in a second
NEED = 3.46e-5 / CATCH                                     # how many times too weak
assert R and 0.9e6 < NEED < 1.3e6


@figure("p4-09-light-from-the-walls", size=(FULL, H), kind="three-views",
        alt="On the left a flask with warm walls that glow, and a molecule inside. On the right three bars on an axis of powers of ten. The walls send ten to the power 7 portions, ten to the 13 would be needed, and the sun "
            "sends ten to the 21.")
def walls(c):
    page(c, FULL, H)
    c.rounded_rect(0.5, 1.6, 5.0, 5.4, 0.35, color=HOT, fill=tint(HOT, 0.95), width=2.4)
    for i, (x, y) in enumerate(((0.75, 2.4), (0.75, 4.6), (4.75, 2.4), (4.75, 4.6), (2.0, 1.85), (3.5, 5.15))):
        dx, dy = 2.75 - x, 3.5 - y
        n = math.hypot(dx, dy)
        u, v = dx / n, dy / n
        pts = [(x + s * u + 0.08 * math.sin(14 * s + i) * v, y + s * v - 0.08 * math.sin(14 * s + i) * u) for s in [j * 0.02 for j in range(int((n - 0.95) / 0.02))]]
        c.path(pts, color=HOT, width=0.9)
        c.arrow(pts[-1], (pts[-1][0] + 0.18 * u, pts[-1][1] + 0.18 * v), color=HOT, width=0.9)
    blob(c, 2.75, 3.5, 0.24)
    text(c, 2.75, 1.1, "The idea of 1919: the light", INK, size=SMALL)
    text(c, 2.75, 0.66, "of the walls brings the energy.", INK, size=SMALL)
    y0, k = 1.35, 0.18
    c.segment((6.5, y0), (12.9, y0), color=INK, width=0.9)
    for x, e, col in ((7.5, WALLS, HOT), (9.7, WALLS * NEED, GREY), (11.9, SUN, COOL)):
        bar(c, x, y0, 1.1, k * math.log10(e), col)
    for x, e, col in ((7.5, r"2 \times 10^{7}", HOT), (9.7, r"2 \times 10^{13}", GREY), (11.9, r"3.5 \times 10^{21}", COOL)):
        c.label((x, y0 + k * int(e.split("{")[1][:-1]) + 0.32), e, pos="center", color=col)
    for x, a, b, col in ((7.5, "walls at", "25 °C send", HOT), (9.7, "the reaction", "would need", GREY), (11.9, "the sun", "sends", COOL)):
        text(c, x, 1.0, a, col, size=SMALL)
        text(c, x, 0.58, b, col, size=SMALL)
    boxed(c, 6.45, 5.85, 13.0, 6.75, "portions of light below 1155 nm,", r"on 1 m$^2$ in 1 s, in powers of ten", step=0.38)
