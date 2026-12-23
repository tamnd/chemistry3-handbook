"""Q1, Chapter 7, fig:gue-too-narrow. For a check: the energy of motion and of the pull for three bells around a proton."""

from _q1_07 import BEST, FULL, INK, KINETIC, POTENTIAL, bar, frame, motion, page, pull, text

from chb.figlib import figure

H = 2.7
BELL = (("A", 0.9), ("B", 0.1), ("C", BEST))
assert [(round(motion(g), 2), round(pull(g), 2)) for _, g in BELL] == [(1.35, -1.51), (0.15, -0.50), (0.42, -0.85)]


@figure("q1-07-check-too-narrow", size=(FULL, H), kind="graph",
        alt="Two bars for each of three bells. Bell A: motion 1.35 and pull minus 1.51. Bell B: motion 0.15 and pull minus 0.50. Bell C: motion 0.42 and pull minus 0.85 hartree.")
def narrow(c):
    page(c, FULL, H)
    f = frame(c, (0, 3), (-2, 2), (1.3, 0.8, 10.4, 6.0))
    f.axes("", r"E/E_\mathrm{h}", xticks=[], yticks=[-2, -1, 0, 1, 2], xat=0, over=0.2)
    for i, (name, g) in enumerate(BELL):
        for d, h, col in ((-0.17, motion(g), KINETIC), (0.17, pull(g), POTENTIAL)):
            bar(c, f(i + 0.5 + d, 0)[0], f(0, 0)[1], f(0, h)[1], 0.85, col, 0.3 if h > 0 else 0.6)
            text(c, *f(i + 0.5 + d, h), f"{h:.2f}".replace("-", "−"), INK, "above" if h > 0 else "below", gap=3)
        text(c, f(i + 0.5, 0)[0], 0.35, f"bell {name}", INK)
    text(c, 10.9, 4.3, "motion", KINETIC, "right", gap=0)
    text(c, 10.9, 2.3, "pull", POTENTIAL, "right", gap=0)
