"""O3, Chapter 10, fig:may-problem-shares. Two flasks with two salts."""

from _o3_10 import GREY, IN, OUT, PURPLE, flask, ion, page, words

from chb.figlib import FULL, figure

H = 2.5
FLASKS = (("flask A", "0.10", "0.010", 10), ("flask B", "0.010", "0.10", 1))
SPOTS = ((-1.25, 0.45), (-0.55, 0.42), (0.75, 0.4), (1.35, 0.48), (-0.95, 1.05), (0.95, 1.0), (-0.45, 1.6), (0.45, 1.55), (-0.62, 2.15), (0.6, 2.2), (0.12, 0.42))


@figure("o3-10-problem-shares-in-a-flask", size=(FULL, H), kind="apparatus",
        alt="Two flasks with water. Flask A has chloride 0.10 and bromide 0.010 mol/L, drawn as ten ions and one. Flask B has chloride 0.010 and bromide 0.10 mol/L. In the middle "
            "of each is one cation.")
def flasks(c):
    page(c, FULL, H)
    for k, (t, chloride, bromide, many) in enumerate(FLASKS):
        x = 2.6 + 6.75 * k
        flask(c, x, 0.8, 5.0, IN, 0.85, 0.56)
        words(c, x, 0.35, t)
        for i, (dx, dy) in enumerate(SPOTS):
            cl = i < many
            ion(c, x + dx, 0.8 + dy, "", PURPLE if cl else OUT, 0.17)
        ion(c, x + 0.1, 0.8 + 1.02, r"$\mathrm{R^+}$", GREY, 0.36)
        for y, ink, name, v in ((4.6, PURPLE, "chloride", chloride), (3.4, OUT, "bromide", bromide)):
            ion(c, x + 1.85, y, "", ink, 0.17)
            words(c, x + 2.15, y, name, ink, "right")
            words(c, x + 2.15, y - 0.45, f"{v} mol/L", ink, "right")
