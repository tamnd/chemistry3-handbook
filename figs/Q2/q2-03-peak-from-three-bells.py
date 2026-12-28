"""Q2, Chapter 3, fig:bas-peak. The function of the hydrogen atom and its best copies from one, two and three bells. The bells are our own search (greatest overlap)."""
from _q2_03 import FORCE, FULL, GOOD, HF, INK, PM, STRUT, WAVE, copy_of, figure, frame, lines, np, page


@figure("q2-03-peak-from-three-bells", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Four curves against the distance from the nucleus from 0 to 200 pm. The dashed curve starts at 1 with a sharp slope and falls slowly. The copy from one bell starts at 0.48, from two bells at 0.69, "
            "from three bells at 0.80. From 40 pm on the copies from two and three bells lie almost on the dashed curve.")
def peak(c):
    page(c, FULL, 2.75)
    f = frame(c, (0, 205), (0, 1.05), (1.35, 1.15, 13.0, 6.35))
    f.axes("", "", grid=True, xticks=[0, 50, 100, 150, 200], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"])
    r = np.linspace(0, 205, 300)
    for n, col, w in ((1, HF, 1.3), (2, FORCE, 1.5), (3, WAVE, 1.7)):
        c.curve([f(a, b) for a, b in zip(r, copy_of(n, r / PM), strict=True)], color=col, width=w)
    c.curve([f(a, b) for a, b in zip(r, np.exp(-r / PM), strict=True)], color=INK, width=1.4, dash="dashed")
    c.text((0.1, 6.7), STRUT + "height of the function, 1 = at the nucleus", pos="right", gap=0)
    c.text((7.2, 0.25), STRUT + "distance from the nucleus, pm")
    for x, y, word, col, to in ((60, 0.93, "the function of hydrogen", INK, (7, 0.88)), (66, 0.80, "three bells", WAVE, (9.5, 0.785)), (72, 0.67, "two bells", FORCE, (18, 0.632)), (105, 0.42, "one bell", HF, (60, 0.34))):
        c.text(f(x, y), STRUT + word, pos="right", gap=2, color=col)
        c.segment(f(x, y), f(*to), color=col, width=0.6)
    lines(c, *f(128, 0.62), "missed: 4.3 percent with one,", "0.32 with two, 0.033 with three", pos="right", color="muted")
