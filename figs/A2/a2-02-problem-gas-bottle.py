"""A2, Chapter 2, fig:mas-lying-bottle. Two peaks near 44 under the lens and the places of four gases. Invented."""

from _a2_02 import FULL, GASES, GREY, MASS, STRUT, Sheet, curve, exact, figure, page, tex


@figure("a2-02-problem-gas-bottle", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="An axis from 43.98 to 44.07. A tall hill stands at 44.0007 and a small hill at 43.9895. Below the axis marks show the places of "
            "the four gases: carbon dioxide 43.9893, dinitrogen monoxide 44.0005, ethanal 44.0257 and propane 44.0621.")
def gas_bottle(c):
    page(c, FULL, 2.7)
    s = Sheet(c, (0.7, 12.8, 2.35, 6.0), 43.98, 44.07, "", (43.98, 44.02, 44.04, 44.06), "", MASS)
    c.tick((s.x(44), 2.35), (0, 1), length=5)
    c.label((s.x(44), 2.35), "44.00", pos="below", size="footnotesize", gap=3.4, tick=True)
    curve(c, s, [(44.0007, 100), (43.9895, 8)], 15000, n=900)
    s.name(44.0007, 1, "44.0007 (100)")
    s.name(43.9895, 0.08, "43.9895 (8)", dy=0.3)
    c.text((6.75, 0.05), STRUT + "mass of the ion in u")
    for name, f, _ in GASES:
        x = s.x(exact(f, True))
        c.arrow((x, 0.98), (x, 1.62), color=GREY, width=1.0)
        c.text((x + {"CO2": -0.15, "N2O": 0.15}.get(f, 0), 0.68), STRUT + tex(f))
