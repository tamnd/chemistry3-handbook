"""Q1, Chapter 8, fig:hli-ladder-of-answers-1. Helium without the push and helium as it is."""

from _q1_08 import FIRST, INK, KINETIC, NONE, SECOND, SEEN, TOTAL, W85, frame, level, page, text, upright

from chb.figlib import figure

H = 3.0


@figure("q1-08-ladder-of-answers-1", size=(W85, H), kind="graph",
        alt="An axis of energy from minus 120 to 0 electronvolts. At zero is the bare nucleus with two free electrons. Left a level at minus 108.85, without the push. Right the measured level at minus 79.005. "
            "Dashed arrows go up from it: 24.587 to the ion with one electron, and 54.418 from there to zero.")
def ladder(c):
    page(c, W85, H)
    f = frame(c, (0, 10), (-120, 0), (1.4, 0.4, 11.1, 6.6))
    upright(c, f, (-120, -100, -80, -60, -40, -20, 0))
    level(c, *(f(x, 0)[0] for x in (0.5, 9.6)), f(0, 0)[1], width=1.4)
    text(c, *f(2.9, 0), "nucleus, both electrons away", INK, "below", gap=4)
    level(c, f(0.7, 0)[0], f(4.0, 0)[0], f(0, NONE)[1])
    text(c, *f(2.35, NONE), f"without the push: ${NONE:.2f}$", INK, "above", gap=4, halo=True)
    level(c, f(5.6, 0)[0], f(9.6, 0)[0], f(0, SEEN)[1])
    text(c, *f(7.6, SEEN), f"measured: ${SEEN:.3f}$", INK, "below", gap=5)
    level(c, f(5.6, 0)[0], f(9.6, 0)[0], f(0, -SECOND)[1], color=TOTAL, width=1.2)
    text(c, *f(5.5, -SECOND), r"$\mathrm{He}^+$", INK, "left", gap=3)
    for a, b, words in ((SEEN, -SECOND, FIRST), (-SECOND, 0, SECOND)):
        c.path([f(6.4, a), f(6.4, b)], color=KINETIC, width=1.4, dash="dashed", arrow="->")
        text(c, *f(6.55, (a + b) / 2), f"{words:.3f} eV", KINETIC, "right", gap=2)
