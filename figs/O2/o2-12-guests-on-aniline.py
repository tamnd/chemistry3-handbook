"""O2, Chapter 12, fig:amn-guests. Aniline with a guest at the opposite corner, as bars from the line of aniline."""

from _o2_12 import IN, PARTNER, RICH, GUESTS, bar, out, page, sticks, words

from chb.figlib import FULL, figure

H = 2.7
ROW = ((r"$\mathrm{NH_2}$", GUESTS["NH2", "across"]["aniline"]), (r"$\mathrm{OCH_3}$", GUESTS["OCH3", "across"]["aniline"]), (r"$\mathrm{CH_3}$", GUESTS["CH3", "across"]["aniline"]),
       (r"$\mathrm{F}$", GUESTS["F", "across"]["aniline"]), (r"$\mathrm{Cl}$", PARTNER["4-chloroaniline"]), (r"$\mathrm{Br}$", PARTNER["4-bromoaniline"]),
       (r"$\mathrm{CN}$", PARTNER["4-aminobenzonitrile"]), (r"$\mathrm{NO_2}$", PARTNER["4-nitroaniline"]))


@figure("o2-12-guests-on-aniline", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, aniline with a guest G at the opposite corner. Right, eight bars from a line at 4.60. Four go up: NH2 to 6.16, OCH3 to 5.34, CH3 to 5.08 and F to 4.65. Four go down: Cl to 3.98, Br "
            "to 3.86, CN to 1.74 and NO2 to 1.02.")
def guests(c):
    page(c, FULL, H)

    def at(p):
        return 0.55 + 0.93 * p

    p = sticks(c, 1.35, 3.6, 6, (0, 2, 4), bondlength=0.72)
    out(c, p[0], (1.35, 3.6), "NH_2", 0.5)
    out(c, p[3], (1.35, 3.6), "G", 0.5, "ink")
    zero = PARTNER["aniline"]
    c.path([(3.55, at(0.4)), (3.55, at(6.7))], color="ink", width=1.0, arrow="->")
    for k in range(1, 7):
        c.path([(3.47, at(k)), (3.55, at(k))], color="ink", width=1.0)
        words(c, 3.35, at(k), f"{k}", pos="left")
    for k, (name, v) in enumerate(ROW):
        x = 4.4 + 1.12 * k
        up = v > zero
        bar(c, x, at(zero), at(v), 0.62, IN if up else RICH, 0.65)
        words(c, x, at(v) + (0.26 if up else -0.26), f"{v:.2f}", IN if up else RICH)
        words(c, x, at(zero) + (-0.3 if up else 0.3), name)
    c.path([(3.55, at(zero)), (12.95, at(zero))], color="ink", width=1.3)
    c.path([(3.85, at(3.05)), (3.85, at(zero) - 0.08)], color="muted", width=0.8, arrow="->")
    words(c, 3.8, at(2.75), "the line: no guest, 4.60", "muted", pos="right")
