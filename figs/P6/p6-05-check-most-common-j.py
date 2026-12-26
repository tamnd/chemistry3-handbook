"""P6, Chapter 5, fig:stp-check-j. Check question: the shares of the levels of HI, CO, chlorine and HD, without names."""

from _p6_05 import FULL, STORE, THETA_R, page, rect, shares, words, SMALL, GREY

from chb.figlib import figure

ORDER = (("a", "CO"), ("b", "HD"), ("c", "Cl2"), ("d", "HI"))
TOPS = {"CO": 7, "HD": 1, "Cl2": 20, "HI": 4}


@figure("p6-05-check-most-common-j", size=(FULL, 3.2), kind="graph",
        alt="Four panels, a to d, with the shares of the levels against J from 0 to 40. In a the highest bar is J = 7, in b it is "
            "J = 1, in c it is J = 20 and in d it is J = 4.")
def f(c):
    page(c, FULL, 3.2)
    for i, (name, g) in enumerate(ORDER):
        x0, y0 = 0.9 + 6.6 * (i % 2), 4.95 - 3.75 * (i // 2)
        p = shares(300 / THETA_R[g], 41)
        assert p.index(max(p)) == TOPS[g]
        k = 2.35 / max(p)
        for j, v in enumerate(p):
            x = x0 + 0.14 * j
            rect(c, x, y0, x + 0.105, y0 + k * v, color=STORE, fill=STORE, k=0.4, width=0.3)
        c.segment((x0 - 0.1, y0), (x0 + 5.85, y0), width=0.9)
        for j in (0, 10, 20, 30, 40):
            c.segment((x0 + 0.14 * j + 0.05, y0), (x0 + 0.14 * j + 0.05, y0 - 0.09), width=0.7)
            words(c, x0 + 0.14 * j + 0.05, y0 - 0.34, str(j), size=SMALL)
        words(c, x0 + 5.3, y0 + 2.1, name)
        words(c, x0 + 4.95, y0 - 0.34, "$J$", size=SMALL, color=GREY)
