"""A2, Chapter 2, fig:mas-three-names. Propane with the molecular ion, the base peak and the fragments."""

from _a2_02 import FULL, MASS, STRUT, balls, figure, mass, page, record


@figure("a2-02-three-names", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="The mass spectrum of propane from m/z 24 to 47. An arrow names the bar at 29 as the base peak, because it is the "
            "tallest. An arrow names the bar at 44 as the molecular ion, because it is the whole molecule. A brace below the other "
            "bars calls them fragments.")
def three_names(c):
    page(c, FULL, 3.0)
    peaks = record("PROPANE", 2.5)
    s = mass(c, (0.5, 13.0, 1.9, 6.1), peaks, 24, 47, (26, 27, 28, 29, 37, 38, 39, 40, 41, 42, 43, 44), axis="")
    c.text((s.x(29), 7.15), STRUT + "base peak", color="accent")
    c.text((s.x(29), 6.7), STRUT + "the tallest bar", color="mutedtext")
    c.text((s.x(44), 6.35), STRUT + "molecular ion", color=MASS)
    c.text((s.x(44), 5.9), STRUT + "the whole molecule", color="mutedtext")
    c.arrow((s.x(44), 5.6), (s.x(44), s.y(0.74)), color="ink", width=1.0)
    c.brace((s.x(43.3), 1.15), (s.x(25.7), 1.15))
    c.text((s.x(34.5), 0.62), STRUT + "fragments: pieces of the molecule")
    c.text((12.9, 0.62), STRUT + "$m/z$", pos="left", gap=0)
    balls(c, "propane", s.x(34), 4.2, 0.5, turn=20, tilt=25)
