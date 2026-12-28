"""P8, Chapter 8: the light that a round ball scatters, for three numbers of members and for three sizes."""

from _p8_08 import EDGE, FULL, HEAD, SEAT, curve, figure, math, page, plot, says, words

R = 1.7                                      # nanometres


def form(q, r=R):
    """The square of the shape of a round ball, 1 in the forward direction."""
    x = q * r
    return 1.0 if x < 1e-4 else (3 * (math.sin(x) - x * math.cos(x)) / x ** 3) ** 2


assert abs(form(1e-3) - 1) < 1e-4 and 0.45 < form(0.95) < 0.65


@figure("p8-08-number-from-scattering", size=(FULL, 3.0), kind="graph",
        alt="Two graphs of the scattered brightness against the angle. Left: hills of one width for 20, 40 and 60 members with the same "
            "amount of soap; the height at zero is in the ratio of the numbers. Right: three hills of one height for balls with radii of "
            "1.2, 1.7 and 3.4 nanometres; the largest ball has the narrowest hill.")
def scattering(c):
    page(c, FULL, 3.0)
    a = plot(c, (1.0, 1.5, 6.2, 6.0), (0, 3), (0, 65), (0, 1, 2, 3), (0, 20, 40, 60), "sideways", "brightness")
    for n, ink in ((20, SEAT), (40, EDGE), (60, HEAD)):
        curve(c, a, lambda q, n=n: n * form(q), 0, 3, ink, 1.8)
        words(c, *a(0.05, n - 10), f"{n}", pos="right", colour=ink)
    words(c, *a(1.35, 55), ["20, 40 and 60", "in one ball"], pos="right")
    b = plot(c, (7.7, 1.5, 12.9, 6.0), (0, 3), (0, 1.08), (0, 1, 2, 3), (0, 1), "sideways", "brightness, forwards = 1")
    for r, ink, q in ((3.4, HEAD, 0.35), (1.7, EDGE, 0.9), (1.2, SEAT, 1.6)):
        curve(c, b, lambda x, r=r: form(x, r), 0, 3, ink, 1.8)
    for r, ink, x, y in ((1.2, SEAT, 1.15, 0.76), (1.7, EDGE, 0.93, 0.12), (3.4, HEAD, 0.05, 0.12)):
        words(c, *b(x, y), f"{r} nm", pos="right", colour=ink)
    words(c, 3.6, 0.3, "the height tells the number", colour="ink")
    words(c, 9.6, 0.3, "the width tells the size", colour="ink")
    says(c, 13.35, 0.3, "computed")
