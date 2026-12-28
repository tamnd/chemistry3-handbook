"""Six ways of making a solid, sorted by the distance that ions have to walk."""

from _m2_making import *

STEPS = (("two crystals side by side", 1e-3, "16 years", GREY), ("two powders, ground by hand", 1e-5, "14 hours", GREY), ("two powders, ground in a mill", 1e-6, "8 minutes", GREY),
         ("fallen out of one solution", 1e-7, "5 s", TEAL), ("a gel", 1e-8, "0.05 s", TEAL), ("exchange in the frame", 4e-10, "0.08 ms", ROSE))


@figure("m2-12-ladder-of-distances", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Six rows with a bar on an axis with powers of ten. Two crystals side by side: 1 millimetre, 16 years. Two powders, ground by hand: 10 micrometres, 14 hours. Ground in a mill: 1 micrometre, 8 minutes. Fallen out of one solution: 100 nanometres, 5 seconds. A gel: 10 nanometres, 0.05 seconds. Exchange in the frame: one cell, 0.4 nanometres, 0.08 milliseconds.")
def ladder(c):
    page(c, FULL, 2.95)
    x0, wide, top = 5.0, 5.9, 6.1
    at = lambda m: x0 + wide * (math.log10(m) + 10) / 7
    low = top - 6 * 0.78 + 0.12
    for k, t in ((-10, "0.1 nm"), (-9, "1 nm"), (-8, "10 nm"), (-7, "100 nm"), (-6, "1 µm"), (-5, "10 µm"), (-4, "0.1 mm"), (-3, "1 mm")):
        c.segment((at(10.0**k), low), (at(10.0**k), top + 0.4), color="#E2E5E9", width=0.6)
        if k % 2:
            words(c, at(10.0**k), low - 0.3, t)
    words(c, x0 - 0.2, 7.05, "the way", "left", "mutedtext")
    words(c, x0, 7.05, "how far the ions walk", "right", "mutedtext")
    words(c, 13.3, 7.05, "time", "left", "mutedtext")
    for k, (name, m, t, ink) in enumerate(STEPS):
        y = top - 0.78 * k
        words(c, x0 - 0.2, y, name, "left")
        c.segment((x0, y), (at(m), y), color=tint(ink, 0.35), width=4.5)
        c.circle((at(m), y), 0.13, fill=ink, color=ink)
        words(c, 13.3, y, t, "left", ink)
    c.segment((x0, low), (x0 + wide, low), color=EDGE, width=1.0)
    note(c, 0.2, 0.3, r"typical sizes, chosen by us; the times are a model with $D_\mathrm{eff} = 10^{-15}$ m²/s", "right")
