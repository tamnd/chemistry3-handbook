"""A2, Chapter 2, fig:mas-opening-lens. The strip with the first question, and the axis near 44 stretched: four gases."""

from _a2_02 import FULL, GASES, GREY, MASS, STRUT, WIDE, exact, figure, page, strip, tex, tint


@figure("a2-02-field-weigh", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="On top the strip of the fourteen questions, with how heavy in colour. In the middle an axis with 43, 44 and 45 and one "
            "mark at 44. Two lines open from it to a second axis from 43.98 to 44.07. There the one mark has become four marks: "
            "carbon dioxide at 43.9893, dinitrogen monoxide at 44.0005, ethanal at 44.0257 and propane at 44.0621.")
def field_weigh(c):
    page(c, FULL, 3.55)
    strip(c, 0, WIDE, 8.98, 2)
    y = 5.35
    c.segment((2.2, y), (11.26, y), color="ink", width=0.8)
    for k, n in enumerate((43, 44, 45)):
        x = 3.23 + 3.5 * k
        c.tick((x, y), (0, 1), length=5)
        c.text((x, y - 0.36), STRUT + str(n), color="mutedtext")
    c.segment((6.73, y), (6.73, y + 0.95), color=MASS, width=3.0)
    lo, hi, x0, x1, b = 43.98, 44.07, 0.85, 12.7, 1.3
    c.region([(6.66, y), (6.8, y), (x1, 3.75), (x0, 3.75)], color=GREY, k=0.88)
    c.rounded_rect(x0 - 0.6, 0.02, x1 + 0.5, 3.75, 0.12, color=GREY, width=0.8, fill="white")
    c.segment((x0, b), (x1, b), color="ink", width=0.8)
    at = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for k in range(10):
        v = lo + 0.01 * k
        c.tick((at(v), b), (0, 1), length=5)
        if k % 2 == 0:
            c.text((at(v), b - 0.36), STRUT + f"{v:.2f}", color="mutedtext")
    c.text((x1, 0.42), STRUT + "mass of the ion in u", pos="left", gap=0, color="mutedtext")
    for name, formula, _ in GASES:
        m = exact(formula, True)
        c.segment((at(m), b), (at(m), b + 1.1), color=MASS, width=2.6)
        c.text((at(m) + (0.1 if formula == "N2O" else -0.1 if formula == "CO2" else 0), b + 1.36), STRUT + tex(formula), color=MASS)
        c.text((at(m) + {"CO2": -0.12, "N2O": 0.62}.get(formula, 0), b + (2.12 if formula != "N2O" else 1.76)),
               STRUT + name, color="ink")
