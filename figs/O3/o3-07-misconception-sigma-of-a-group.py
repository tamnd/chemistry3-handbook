"""O3, Chapter 7, fig:ham-wrong-one-sigma. Three numbers of the methoxy group."""

from _o3_07 import FULL, PULL, PUSH, bar, figure, page, say


@figure("o3-07-misconception-sigma-of-a-group", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="Three bars for the methoxy group. From meta in the acid plus 0.12, to the right. From para in the acid minus 0.27, to the left. "
            "From para beside a plus minus 0.78, three times as far to the left.")
def one_sigma(c):
    page(c, FULL, 1.6)
    zero, scale = 11.3, 6.6
    rows = ((3.0, r"from \textit{meta}, in the acid", 0.12, r"$\sigma_m$"), (2.1, r"from \textit{para}, in the acid", -0.27, r"$\sigma_p$"),
            (1.2, r"from \textit{para}, beside a plus", -0.78, r"$\sigma_p^+$"))
    for y, words, v, sign in rows:
        bar(c, zero, y, scale * v, 0.5, PULL if v > 0 else PUSH)
        say(c, 0.3, y, words, pos="right")
        say(c, 4.75, y, sign)
        say(c, zero + scale * v + (0.12 if v > 0 else -0.12), y, f"$+{v:.2f}$" if v > 0 else f"${v:.2f}$", PULL if v > 0 else PUSH, "right" if v > 0 else "left")
    c.segment((zero, 0.75), (zero, 3.45), color="ink", width=1.1)
    say(c, zero - 0.15, 0.4, "pushes", PUSH, "left")
    say(c, zero + 0.15, 0.4, "pulls", PULL, "right")
    say(c, zero, 3.7, "0", "mutedtext")
