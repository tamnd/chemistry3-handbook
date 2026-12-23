"""Q1, Chapter 14, fig:mis-small-dipole-wrong-sign. The dipole of CO against the distance, by one determinant and by coupled clusters."""

from _q1_14 import BETTER, INK, ONE, TRUE, WALL, frame, page, read, text

from chb.figlib import figure

W, H = 5.0, 2.9


@figure("q1-14-small-dipole-wrong-sign", size=(W, H), kind="graph",
        alt="Two falling lines: the dipole of carbon monoxide against the distance of the nuclei from 95 to 135 picometres. Both change their sign. At the length of the bond, 113 picometres, coupled clusters are at plus 0.13 debye, on the side with the minus end at the carbon, beside the measured dot at 0.12. One determinant is at minus 0.27 debye, on the other side of the zero line.")
def dipole(c):
    page(c, W, H)
    r = read("co-dipole")
    x = [100 * q["R_angstrom"] for q in r]
    f = frame(c, (95, 135), (-1.6, 1.6), (1.3, 0.9, 9.6, 6.2))
    f.axes("", "", xticks=(100, 110, 120, 130), yticks=(-1, 0, 1), yticklabels=["$-1$", "0", "1"], over=(0.1, 0.2))
    c.segment(f(95, 0), f(135, 0), color=INK, width=0.9)
    for k, col, dash, words in (("one_debye", ONE, "dashed", "one determinant"), ("cc_debye", BETTER, "solid", "coupled clusters")):
        p = [(a, q[k]) for a, q in zip(x, r) if a <= 135 and abs(q[k]) < 1.6]
        f.curve(([a for a, _ in p], [b for _, b in p]), color=col, width=2.0, dash=dash)
        text(c, *f(*p[-1]), words, col, "right", gap=5)
    best = next(q for q in r if abs(q["R_angstrom"] - 1.128323) < 1e-6)
    assert best["one_debye"] < 0 < best["cc_debye"]
    c.segment(f(112.8323, -1.6), f(112.8323, 1.6), color=WALL, width=0.8, dash="dotted")
    c.circle(f(112.8323, 0.122), 0.13, n=40, color=TRUE, fill=TRUE)
    text(c, *f(113.4, 0.33), "measured", INK, "right", gap=0)
    text(c, 0.1, 6.85, "dipole in D", INK, "right", gap=0)
    text(c, *f(115, -1.6), "distance of the nuclei in pm", INK, "below", gap=18)
    text(c, 11.3, 6.0, r"$^-\mathrm{CO}^+$", INK, size="small")
    text(c, 11.3, 1.1, r"$^+\mathrm{CO}^-$", INK, size="small")
