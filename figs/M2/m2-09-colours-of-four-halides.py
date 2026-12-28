"""The colour that an electron in an empty place takes away, for four salts, against the distance between neighbours."""

from _m2_vac import *

SALTS = (("NaCl", 282.0, 2.75, "yellow"), ("NaBr", 297.8, 2.34, ""), ("KCl", 314.4, 2.30, ""), ("KBr", 328.9, 2.05, ""))
STEPS = ((1.75, 1.91, "#DC2626"), (1.91, 2.07, "#F97316"), (2.07, 2.17, "#FACC15"), (2.17, 2.48, "#22C55E"), (2.48, 2.76, "#3B82F6"), (2.76, 3.10, "#7C3AED"))


@figure("m2-09-colours-of-four-halides", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Energy of the light that is taken, against the distance between neighbours. Filled dots: sodium chloride 2.75 electronvolt at 282 picometres, sodium bromide 2.34 at 298, potassium chloride 2.30 at 314, potassium bromide 2.05 at 329. A dashed curve, the box fitted at sodium chloride, falls with one over the square of the distance and passes close to the other three. Behind the dots lie the colours from red at 1.8 to violet at 3.1.")
def colours(c):
    page(c, FULL, 3.0)
    x, y, w, h = 1.6, 1.3, 7.6, 5.3
    for a, b, ink in STEPS:
        c.polygon([(x, y + h * (a - 1.75) / 1.35), (x + w, y + h * (a - 1.75) / 1.35), (x + w, y + h * (b - 1.75) / 1.35), (x, y + h * (b - 1.75) / 1.35)], fill=tint(ink, 0.72), color=tint(ink, 0.72), width=0.2)
    at = plot(c, x, y, w, h, (270, 340), (1.75, 3.10), [270, 290, 310, 330], [1.8, 2.2, 2.6, 3.0], "distance between neighbours in pm", "energy taken in eV", grid=False, ywords=["1.8", "2.2", "2.6", "3.0"], below=0.85)
    curve(c, at, lambda d: 2.75 * (282.0 / d) ** 2, 270, 340, INK2, 1.6, 60, "dashed")
    for name, d, e, _ in SALTS:
        p = at(d, e)
        c.circle(p, 0.11, fill="ink", color="ink")
        words(c, p[0] + (0.2 if name != "NaBr" else -0.2), p[1] + (0.28 if name != "NaBr" else -0.28), name, "right" if name != "NaBr" else "left")
    for a, b, t in ((1.75, 1.91, "red"), (1.91, 2.07, "orange"), (2.07, 2.17, "yellow"), (2.17, 2.48, "green"), (2.48, 2.76, "blue"), (2.76, 3.10, "violet")):
        words(c, x + w + 0.2, at(270, (a + b) / 2)[1], t, "right", "mutedtext")
    lines(c, 10.85, 3.9, ("dots:", "measured", "dashed:", "box model", "through NaCl"), "right", line=0.46)
