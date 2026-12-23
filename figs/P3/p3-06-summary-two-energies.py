"""P3, Chapter 6, fig:gib-summary-two-energies. The way of the chapter as a map."""

from _p3_06 import ENTROPY, FREE, GREY, HEAT, STOCK, WORK, box, link, page

from chb.figlib import FULL, figure

H = 3.55


@figure("p3-06-summary-two-energies", size=(FULL, H), kind="drawing",
        alt="A map. At the top: system and room together gain entropy. From there to two energies: G falls at constant pressure, A falls at constant volume. Both lead to the most work. Then to the slopes of G: minus S with "
            "the temperature, V with the pressure. From the slopes to three ends: two orders give one number, the lowest line wins, and the slope of G over T is H.")
def way(c):
    page(c, FULL, H)
    a = box(c, 6.7, 8.4, 7.6, 0.75, "system and room together gain entropy", ENTROPY, True)
    b = box(c, 3.0, 6.75, 5.2, 1.1, ["constant $T$ and $p$:", "$G = H - TS$ falls"], FREE)
    d = box(c, 10.45, 6.75, 5.2, 1.1, ["constant $T$ and $V$:", "$A = U - TS$ falls"], FREE)
    e = box(c, 3.0, 4.75, 5.2, 1.1, ["the most work beyond", r"pushing the air is $-\Delta G$"], WORK)
    f = box(c, 10.45, 4.75, 5.2, 1.1, ["$U, H, A, G$: one curve", "and its tangents"], GREY)
    g = box(c, 6.7, 2.95, 7.6, 0.75, r"$\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$", STOCK, True)
    h = box(c, 2.1, 0.9, 4.0, 1.3, ["two orders, one number:", "entropy with a ruler"], ENTROPY)
    i = box(c, 6.7, 0.9, 4.0, 1.3, ["the lowest line", "of $G$ wins"], FREE)
    k = box(c, 11.3, 0.9, 4.0, 1.3, [r"the slope of $\Delta G/T$", r"with $1/T$ is $\Delta H$"], HEAT)
    for p, q in ((a, b), (a, d), (b, e), (d, f), (e, g), (f, g), (g, h), (g, i), (g, k)):
        link(c, p, q)
