"""Q1, Chapter 13, fig:scf-h2-one-step. The rounds of HeH+ beside the one sum of H2."""
from _q1_13 import END, FULL, H2, KINETIC, ONE, SQUARE, TOTAL, TWO, box, frame, lines, math, np, nucleus, page, phi, R

from chb.figlib import figure


@figure("q1-13-h2-in-one-step", size=(FULL, 2.75), kind="drawing",
        alt="Two columns. Left, HeH plus with a high function at He and a low one at H: the boxes push, orbital and cloud stand in a circle, which is walked four times; then the coefficients are 0.80 and 0.34. "
            "Right, H2 with two equal functions: c one equals c two equals 0.5489, and the energy is one sum, twice minus 1.2528 plus 0.6746 plus 0.7143, that is minus 1.1167.")
def columns(c):
    page(c, FULL, 2.75)
    c1, c2 = math.sqrt(END[0] / 2), math.sqrt(END[2] / 2)
    assert (round(c1, 2), round(c2, 2)) == (0.80, 0.34)
    s = H2["S"]
    each, h = 1 / math.sqrt(2 * (1 + s)), (H2["H11"] + H2["H12"]) / (1 + s)
    j = (H2["11|11"] + H2["11|22"] + 4 * H2["11|12"] + 2 * H2["12|12"]) / (2 * (1 + s) ** 2)
    assert (round(each, 4), round(h, 4), round(j, 4), round(2 * h + j + 1 / 1.4, 4)) == (0.5489, -1.2528, 0.6746, -1.1167)
    c.segment((6.73, 0.3), (6.73, 6.7), color="light", width=0.9)
    for x0, name, values, apart, words in ((0.4, r"\mathrm{HeH}^+", (c1, c2), R, "unequal atoms"), (7.3, r"\mathrm{H}_2", (each, each), 1.4, "equal atoms")):
        c.label((x0, 6.55), name, pos="right", size="large", gap=0)
        c.text((x0 + 5.75, 6.55), words, pos="left", gap=0, color="muted")
        f = frame(c, (-2, 3.5), (0, 1.15), (x0 + 0.4, 4.3, x0 + 5.4, 6.1))
        x = np.linspace(-2, 3.5, 240)
        first = phi(1, x) if name[8] == "H" and "He" in name else phi(2, x + R)
        c.path(f.pts(x, values[0] * first), color=ONE, width=1.5)
        c.path(f.pts(x, values[1] * phi(2, x - apart + R)), color=TWO, width=1.5)
        c.segment(f(-2, 0), f(3.5, 0), color="muted", width=0.7)
        nucleus(c, f(0, 0), "He" if "He" in name else "H", r=0.18)
        nucleus(c, f(apart, 0), "H", r=0.18)
    # the circle
    for x, words, colour in ((0.3, "push", KINETIC), (2.45, "orbital", ONE), (4.6, "cloud", SQUARE)):
        box(c, x, 2.55, x + 1.6, 3.25, words, color=colour)
    for x in (1.95, 4.1):
        c.path([(x, 2.9), (x + 0.45, 2.9)], color=TOTAL, width=1.2, arrow="->")
    c.path([(5.4, 2.5), (5.4, 1.95), (1.1, 1.95), (1.1, 2.5)], color=TOTAL, width=1.2, arrow="->")
    c.text((3.25, 1.65), "round after round", color="muted")
    c.label((3.25, 1.05), "c_1 = 0.80", pos="center", color=ONE)
    c.label((3.25, 0.55), "c_2 = 0.34", pos="center", color=TWO)
    # the sum
    c.label((9.95, 3.25), r"c_1 = c_2 = 0.5489", pos="center")
    for i, (words, formula, value) in enumerate((("two electrons", "2h", "{-}2.5056"), ("their push", "J", "0.6746"), ("the nuclei", "1/R", "0.7143"))):
        y = 2.6 - 0.5 * i
        lines(c, 7.3, y, words, pos="right", color="muted")
        c.label((10.75, y), formula, pos="center")
        c.label((13.0, y), value, pos="left", gap=0)
    c.segment((7.3, 1.25), (13.05, 1.25), color=TOTAL, width=0.9)
    c.text((7.3, 0.85), "energy, in $E_\\mathrm{h}$", pos="right", gap=0)
    c.label((13.0, 0.85), "{-}1.1167", pos="left", gap=0)
