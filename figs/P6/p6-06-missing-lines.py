"""P6, Chapter 6, fig:oph-lines. The shares of the levels at 298 K for three molecules with other spins."""

from _p6_06 import EVEN, FULL, GREY, ODD, SMALL, STORE, THETA_R, level, page, rect, words

from chb.figlib import figure

T = 298.15
N14, N15, O16 = 14.003074, 15.000109, 15.994915


@figure("p6-06-missing-lines", size=(FULL, 3.2), kind="graph",
        alt="Three bar graphs over J from 0 to 20 at 298 kelvin. Nitrogen 14: even bars are twice as high as the odd ones beside them. "
            "Nitrogen 15: odd bars are three times as high as the even ones. Oxygen 16: only odd bars, each second place is empty.")
def f(c):
    page(c, FULL, 3.2)
    cold = THETA_R["N2"]
    y0, k = 1.3, 0.33
    for i, (name, theta, even_w, odd_w, rule) in enumerate((
            (r"$^{14}$N$_2$", cold, 6, 3, "6 to 3"), (r"$^{15}$N$_2$", cold * N14 / N15, 1, 3, "1 to 3"),
            (r"$^{16}$O$_2$", THETA_R["O2"], 0, 1, "0 to 1"))):
        x0 = 0.6 + 4.4 * i
        w = [(odd_w if j % 2 else even_w) * level(j, T, theta) for j in range(60)]
        total = sum(w)
        c.segment((x0 - 0.1, y0), (x0 + 3.95, y0), width=0.9)
        for j in range(21):
            x, v = x0 + 0.185 * j, 100 * w[j] / total
            color = ODD if j % 2 else EVEN
            if v:
                rect(c, x, y0, x + 0.15, y0 + k * v, color=color, fill=color, k=0.35 if j % 2 else 0.85, width=0.7)
            if j % 5 == 0:
                words(c, x + 0.075, y0 - 0.32, str(j), size=SMALL)
        words(c, x0 + 1.9, 7.55, name)
        words(c, x0 + 1.9, 7.0, "even to odd: " + rule, size=SMALL, color=STORE)
        if i == 0:
            assert [f"{100 * v / total:.2f}" for v in w[:8]] == ["1.28", "1.88", "6.02", "3.98", "9.48", "5.26", "11.08", "5.59"]
        assert max(100 * v / total for v in w) * k + y0 < 6.8, max(w) / total
    words(c, 6.7, 0.4, "level $J$. Height: share of the molecules", color=STORE)
    c.segment((4.65, 1.0), (4.65, 7.6), color=GREY, width=0.4)
    c.segment((9.05, 1.0), (9.05, 7.6), color=GREY, width=0.4)
