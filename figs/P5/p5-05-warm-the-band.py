"""P5, Chapter 5, fig:hcl-warm. The band at 298 K and at 1000 K for the same number of molecules."""

from _p5_05 import FULL, LIGHT, MARKED, Frame, base, branches, crowd, figure, hcl, line, page, say, says

H = 3.4


def tallest(T):
    """The strength of the tallest tooth, for one molecule: the crowd, the directions and the place."""
    c = crowd(LIGHT[1], T, LIGHT[3])
    letter, j, p, _ = max(hcl(T), key=lambda x: x[3])
    return c[j] * (j + 1 if letter == "R" else j) / (2 * j + 1) * p


@figure("p5-05-warm-the-band", size=(FULL, H), kind="spectrum",
        alt="Two bands of hydrogen chloride, one above the other, on the same axis from 2500 to 3200. Above, at 298 K, two high narrow hills with their tops at P(3) and R(2), 123 apart. Below, at 1000 K, two hills of about half the height that reach much farther out, with their tops at P(5) and R(5), 222 apart. The hole stands at the same place.")
def draw(c):
    page(c, FULL, H)
    low = tallest(1000) / tallest(298)
    assert f"{low:.2f}" == "0.53"
    for T, y0, tops, apart in ((298, 4.95, (("P", 3), ("R", 2)), 123), (1000, 1.3, (("P", 5), ("R", 5)), 222)):
        f = Frame(c, (2500, 3200), (0, 1), (0.6, y0, 12.9, y0 + 2.75))
        lines = [(a, j, p, s * (1 if T == 298 else low)) for a, j, p, s in hcl(T) if 2500 < p < 3200]
        branches(c, lines, f, 1.5)
        base(c, f, "place, cm⁻¹" if T == 1000 else "", range(2500, 3101, 100), numbers=T == 1000)
        a, b = (line(lines, *t) for t in tops)
        assert round(b[2] - a[2]) == apart
        y = max(a[3], b[3]) + (0.1 if T == 298 else 0.12)
        c.arrow(f(a[2], y), f(b[2], y), color=MARKED, width=1.3, both=True)
        say(c, *(f((a[2] + b[2]) / 2, y) + (0, 0.25)), f"{apart} cm⁻¹", pos="center", color=MARKED)
        say(c, 0.6, y0 + 2.3, f"{T} K")
    says(c, 0.6, 0.3, "calculated for the same number of molecules", pos="right")
