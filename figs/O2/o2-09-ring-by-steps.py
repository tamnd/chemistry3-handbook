"""O2, Chapter 9, fig:bnz-ring-by-steps. Three steps of hydrogen, from the enthalpies of formation. The first one goes up."""

from _o2_09 import FORMED, OUT, WRONG, page, sticks, words

from chb.figlib import FULL, figure

H = 3.5
FLOOR, UNIT = 0.9, 5.0 / 227.7


@figure("o2-09-ring-by-steps", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Four levels from left to right. Benzene, the diene with an arrow up of plus 21.7, cyclohexene with an arrow down of minus 108.9, and cyclohexane with an arrow down of minus "
            "118.8, all in kJ/mol. One molecule of hydrogen comes in at each step.")
def steps(c):
    page(c, FULL, H)
    base = FORMED["cyclohexane"][0]
    order = [("benzene", (0, 2, 4), 1.5), ("cyclohexa-1,3-diene", (1, 3), 4.9), ("cyclohexene", (1,), 8.3), ("cyclohexane", (), 11.7)]
    y = {n: FLOOR + UNIT * (FORMED[n][0] - base) for n, _, _ in order}
    for k, (n, d, x) in enumerate(order):
        c.path([(x - 1.05, y[n]), (x + 1.05, y[n])], color=OUT if k else "ink", width=2.2)
        sticks(c, x, y[n] + 0.95, 6, d, bondlength=0.62)
        words(c, x, y[n] - 0.38 if k != 1 else y[n] + 1.95, n)
        if k:
            m, _, xm = order[k - 1]
            v = FORMED[n][0] - FORMED[m][0]
            colour = WRONG if v > 0 else OUT
            mid = (x + xm) / 2
            c.path([(xm + 1.05, y[m]), (x - 1.05, y[m])], color="muted", width=0.6, dash="dotted")
            c.path([(mid + 0.45, y[m]), (mid + 0.45, y[n])], color=colour, width=1.6, arrow="->")
            words(c, mid + 0.3, y[m] + 0.38 if v < 0 else y[m] - 0.95, r"$\mathrm{+\,H_2}$", "muted")
            if v > 0:
                words(c, mid + 0.35, y[m] - 0.42, f"$+{v:.1f}$", colour)
            else:
                words(c, mid + 0.3, (y[m] + y[n]) / 2, f"$-{abs(v):.1f}$", colour, "left")
    words(c, 0.4, 0.35, "height in kJ/mol", OUT, "right")
