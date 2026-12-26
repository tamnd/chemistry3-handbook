"""O3, Chapter 8, fig:kie-one-in-ninety. Ninety-three carbon atoms, one of them carbon-13."""

from _o3_08 import GREY, HEAVY, figure, page, say, tint
@figure("o3-08-one-in-ninety", size=(4.77, 1.35), aspect="auto", kind="particles",
        alt="Three rows of 31 small circles, 93 in all. One of them is filled and has the number 13.")
def one_in_ninety(c):
    page(c, 4.77, 1.35)
    for k in range(93):
        x, y = 0.4 + 0.375 * (k % 31), 2.35 - 0.62 * (k // 31)
        if k != 50:
            c.circle((x, y), 0.14, fill=tint(GREY, 0.85), color=GREY, width=0.7)
        else:
            c.circle((x, y), 0.17, fill=HEAVY, color=HEAVY, width=0.9)
            c.arrow((x + 0.5, 0.42), (x + 0.08, y - 0.24), color="ink", width=0.8)
            c.text((x + 0.55, 0.38), "$^{13}\\mathrm{C}$: the line in the spectrum", pos="right", color=HEAVY, gap=2)
    say(c, 0.3, 3.05, "93 carbon atoms of one place", "mutedtext", "right")
