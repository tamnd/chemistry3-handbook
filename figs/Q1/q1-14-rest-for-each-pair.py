"""Q1, Chapter 14, fig:mis-rest-for-each-pair. The correlation energy of the atoms from helium to neon against half the number of electrons."""

from _q1_14 import BETTER, FULL, GREY, INK, frame, page, read, text

from chb.figlib import figure

H = 3.0


@figure("q1-14-rest-for-each-pair", size=(FULL, H), kind="graph",
        alt="A graph with half the number of electrons from 0 to 5 and the rest from 0 to 11 electronvolts. The dots climb from helium with 1.1 over lithium with 1.2, beryllium with 2.6 and nitrogen with 5.1 to neon with 10.7. Two thin lines from the origin have slopes of 1 and 2 electronvolts for each pair, and most of the dots lie between them.")
def rest(c):
    page(c, FULL, H)
    f = frame(c, (0, 5.4), (0, 11.5), (1.2, 1.15, 11.4, 6.7))
    f.axes("", "", xticks=range(6), yticks=range(0, 11, 2), over=(0.1, 0.2))
    for k, words in ((1, "1 eV for each pair"), (2, "2 eV for each pair")):
        c.segment(f(0, 0), f(5.4, 5.4 * k), color=GREY, width=1.1, dash="dashed")
        text(c, *(f(5.4, 5.4) if k == 1 else f(3.25, 7.35)), "1 eV" if k == 1 else words, GREY, "right" if k == 1 else "left", gap=5)
    for i, r in enumerate(read("atoms-rest")):
        p = f((i + 2) / 2, r["rest_eV"])
        c.circle(p, 0.12, n=40, color=BETTER, fill=BETTER)
        text(c, *p, r["atom"], INK, "below" if r["atom"] in ("He", "Li") else "right" if r["atom"] != "Ne" else "left", gap=1.5 if r["atom"] in ("He", "Li") else 6)
    text(c, 0.15, 7.25, "the rest in eV", INK, "right", gap=0)
    text(c, *f(2.7, 0), "half the number of electrons", INK, "below", gap=20)
