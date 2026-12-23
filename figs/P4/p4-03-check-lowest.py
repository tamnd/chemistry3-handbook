"""P4, Chapter 3, fig:hon-check-lowest. A map of Q for an invented run."""

from _p4_03 import HIDDEN, WIDE, fit, frame, left, np, page, ring, tint, valley

from chb.figlib import FILL, figure

T = np.arange(0, 17, 2.0)
C = np.array([60.3, 48.0, 37.5, 27.9, 23.9, 18.5, 13.7, 11.8, 9.2])        # invented
B = fit(left, T, C, (60, 0.12))
assert f"{B.b[1]:.2f}" == "0.12" and round(B.b[0]) == 60 and round(valley(T, C, 0.11, 0)[2], 1) == 58.5


@figure("p4-03-check-lowest", size=(WIDE, 2.7), kind="graph",
        alt="A map with k from 0.10 to 0.14 and c0 from 54 to 66. Closed lines for Q equal to 5, 10, 20 and 40 lie at a slant around k 0.12 and c0 60.")
def lowest(c):
    page(c, WIDE, 2.7)
    f = frame(c, (0.095, 0.145), (54, 67), (1.0, 0.95, 9.0, 6.1))
    f.axes("k", "c_0", "1/min", "", xticks=(0.10, 0.11, 0.12, 0.13, 0.14), yticks=(55, 60, 65), over=0.2,
           xticklabels=("0.10", "0.11", "0.12", "0.13", "0.14"))
    for level, shade in ((40, 0.88), (20, 0.75), (10, 0.6), (5, 0.35)):
        c.path([tuple(f(*p)) for p in ring(T, C, level, 0.08, 0.17)], closed=True, color=HIDDEN, width=0.7, fill=tint(HIDDEN, shade), layer=FILL)
    for level, k in ((40, 0.1125), (10, 0.1165)):
        c.label(f(k, valley(T, C, k, level)[0][1]), str(level), pos="above", gap=2, color=HIDDEN)
