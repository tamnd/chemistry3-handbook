"""Q2, Chapter 7, fig:cnf-check-share. Three shapes with their copies, and their three shares at 298.15 K in the wrong order."""
from _q2_07 import EXACT, FULL, GREY, HYBRID, INK, XTB, figure, page, rect, shares, words


@figure("q2-07-check-share", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="On the left are three levels: P at 0 kJ/mol with one line, Q at 1.0 with two lines and R at 4.0 with four lines. On the right are three boxes with the shares 43, 32 and 25 percent, with a question mark at each.")
def check(c):
    page(c, FULL, 2.4)
    p, q, r = (100 * w for w in shares([(1, 0), (2, 1.0), (4, 4.0)]))
    assert (round(p), round(q), round(r)) == (32, 43, 25)
    y0, k = 0.85, 1.0
    c.arrow((0.75, y0 - 0.2), (0.75, 5.35), color=GREY, width=0.8)
    for e in range(5):
        c.segment((0.67, y0 + k * e), (0.75, y0 + k * e), color=GREY, width=0.8)
        words(c, 0.55, y0 + k * e, str(e), pos="left", gap=0)
    words(c, 0.1, 5.75, "Gibbs energy, kJ/mol", pos="right", gap=0)
    for name, e, n, x, col in (("P", 0, 1, 1.5, XTB), ("Q", 1, 2, 3.0, HYBRID), ("R", 4, 4, 5.0, EXACT)):
        for i in range(n):
            c.segment((x + 0.6 * i, y0 + k * e), (x + 0.6 * i + 0.45, y0 + k * e), color=col, width=2.4)
        words(c, x + 0.3 * n - 0.08, y0 + k * e + 0.4, name, color=col)
    for i, v in enumerate((q, p, r)):
        y = 4.6 - 1.4 * i
        rect(c, 9.6, y - 0.45, 12.2, y + 0.45, color=INK, fill=INK, k=0.95)
        words(c, 10.9, y, f"{v:.0f} percent")
        words(c, 9.2, y, "?", color=GREY)
