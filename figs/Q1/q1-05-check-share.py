"""Q1, Chapter 5, fig:hat-check-share. The radial distribution of 1s with the two areas on both sides of 53 pm."""

from _q1_05 import A0, INK, POTENTIAL, SQUARE, WIDE, frame, np, page, share, shell, text, under

from chb.figlib import figure

H = 2.3
assert round(share(1, 0, 0, A0), 3) == 0.323


@figure("q1-05-check-share", size=(WIDE, H), kind="graph",
        alt="The curve P of 1s from 0 to 300 picometres with a line at its hill, at 53 picometres. The area to the left of the line is marked 1, and the area to the right of it is marked 2.")
def areas(c):
    page(c, WIDE, H)
    f = frame(c, (0, 300), (0, 11.5), (1.0, 0.85, 9.2, 4.9))
    f.axes("r", "P", "pm", r"nm^{-1}", xticks=(0, 53, 100, 200, 300), yticks=(0, 5, 10), over=(0.25, 0.3))
    g = lambda r: 1e3 * float(shell(1, 0, r))
    under(c, f, g, 0, A0, color=POTENTIAL, k=0.72)
    under(c, f, g, A0, 300)
    c.path([f(r, g(r)) for r in np.linspace(0, 300, 200)], color=SQUARE, width=1.9)
    c.segment(f(A0, 0), f(A0, g(A0)), color=INK, width=1.0, dash="dashed")
    text(c, *f(35, 2.6), "1", INK, gap=0, size="normalsize")
    text(c, *f(90, 2.6), "2", INK, gap=0, size="normalsize")
