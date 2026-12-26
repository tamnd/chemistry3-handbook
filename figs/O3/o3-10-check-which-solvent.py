"""O3, Chapter 10, fig:may-check-solvent. Three flasks with the same salt and the same cation."""

from _o3_10 import CENTRE, GREY, IN, OUT, PURPLE, flask, ion, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o3-10-check-which-solvent", size=(FULL, H), kind="apparatus",
        alt="Three flasks with the same amount of a chloride salt and the same cation with E = -4.72. Flask 1 has water, flask 2 has 80 percent ethanol, flask 3 has ethanol.")
def three(c):
    page(c, FULL, H)
    for k, (t, ink) in enumerate((("water", IN), (r"80\,\% ethanol", GREY), ("ethanol", CENTRE))):
        x = 2.4 + 4.33 * k
        flask(c, x, 1.3, 4.3, ink, 0.82, 0.5)
        for dx, dy in ((-1.0, 0.45), (0.95, 0.5), (0.15, 1.6)):
            ion(c, x + dx, 1.3 + dy, r"$\mathrm{Cl^-}$", PURPLE, 0.33)
        ion(c, x - 0.1, 2.15 - 0.2, r"$\mathrm{R^+}$", OUT, 0.33)
        words(c, x, 0.85, f"flask {k + 1}: {t}")
    words(c, 6.73, 0.3, r"$\mathrm{R^+}$: the cation with $E = -4.72$", OUT)
    words(c, 6.73, 6.15, "the same salt, the same amount", GREY)
