"""Q1, Chapter 14, fig:mis-pull-h2-again. H2 is pulled: one determinant, two configurations, all of them, and the two shares."""

from _q1_14 import BETTER, FULL, INK, ONE, SQUARE, TRUE, WALL, bar, frame, page, read, text

from chb.figlib import figure

H = 3.2
AT = 3


@figure("q1-14-pull-h2-again", size=(FULL, H), kind="graph",
        alt="Left the energy of hydrogen against the distance from 1 to 10 bohr. One determinant has a valley and then climbs far above two atoms. Two configurations and all configurations run into the line of two atoms. A dotted line marks 3 bohr. Right two bars with the shares there, 89 and 11 percent.")
def pull(c):
    page(c, FULL, H)
    r = read("h2-curve")
    x = [q["R_bohr"] for q in r]
    f = frame(c, (1, 10), (-1.2, -0.75), (1.55, 1.15, 9.0, 7.0))
    f.axes("", "", xticks=(2, 4, 6, 8, 10), yticks=(-1.2, -1.1, -1, -0.9, -0.8), yticklabels=["$-1.2$", "$-1.1$", "$-1.0$", "$-0.9$", "$-0.8$"], over=(0.1, 0.2))
    c.segment(f(1, -1), f(10, -1), color=WALL, width=0.8, dash="dotted")
    for k, col, dash, w in (("E_one", ONE, "dashed", 2.0), ("E_two", SQUARE, "dashdotted", 1.7), ("E_all", BETTER, "solid", 1.9)):
        f.curve((x, [q[k] for q in r]), color=col, dash=dash, width=w)
    now = next(q for q in r if q["R_bohr"] == AT)
    c.segment(f(AT, -1.2), f(AT, -0.8), color=INK, width=0.8, dash="dotted")
    for k, col in (("E_one", ONE), ("E_two", SQUARE), ("E_all", BETTER)):
        assert now["E_one"] > now["E_two"] > now["E_all"]
        c.circle(f(AT, now[k]), 0.1, n=30, color=col, fill="white" if k == "E_two" else col, width=1.2)
    text(c, *f(5.6, -0.785), "one determinant", ONE, "left", gap=0)
    text(c, *f(4.4, -1.035), "two configurations", SQUARE, "right", gap=0)
    text(c, *f(3.6, -1.075), "all configurations", BETTER, "right", gap=0)
    text(c, *f(9.9, -0.975), "two atoms", INK, "left", gap=0)
    text(c, 0.15, 7.6, r"energy in $E_\mathrm{h}$", INK, "right", gap=0)
    text(c, *f(5.5, -1.2), "distance in bohr", INK, "below", gap=20)
    for i, k in enumerate(("share1_two", "share2_two")):
        s = now[k]
        bar(c, 10.75 + 1.65 * i, 1.6, 1.1, 4.6 * s, SQUARE, 0.45 if i == 0 else 0.75)
        text(c, 10.75 + 1.65 * i, 1.6 + 4.6 * s, rf"{100 * s:.0f}\,\%", INK, "above", gap=3)
        text(c, 10.75 + 1.65 * i, 1.6, (r"$\psi_1\psi_1$", r"$\psi_2\psi_2$")[i], INK, "below", gap=5)
    text(c, 11.55, 7.0, "shares at 3 bohr", INK)
