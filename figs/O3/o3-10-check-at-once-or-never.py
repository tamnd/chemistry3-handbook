"""O3, Chapter 10, fig:may-check-times. Four pairs with their numbers."""

from _o3_10 import GREY, IN, NAMES, OUT, PARTNERS, box, page, words

from chb.figlib import FULL, figure

H = 2.4
PAIRS = (("methylenecyclopentane", 3.63), ("(Z)-but-2-ene", 0.0), ("styrene", -4.72), ("(Z)-but-2-ene", -5.53))


@figure("o3-10-check-at-once-or-never", size=(FULL, H), kind="drawing",
        alt="Four cards. Pair 1: methylenecyclopentane, N 2.82, slope 0.90, E 3.63. Pair 2: (Z)-but-2-ene, N -2.44, slope 1.09, E 0.00. Pair 3: styrene, N 0.78, slope 0.95, "
            "E -4.72. Pair 4: (Z)-but-2-ene, N -2.44, slope 1.09, E -5.53.")
def cards(c):
    page(c, FULL, H)
    for k, (name, e) in enumerate(PAIRS):
        x, y = 0.15 + 6.68 * (k % 2), 3.2 - 2.95 * (k // 2)
        (n, s), _, _ = PARTNERS[name]
        box(c, x, y, x + 6.45, y + 2.65, GREY, 0.95)
        words(c, x + 0.3, y + 2.2, f"pair {k + 1}", "mutedtext", "right")
        words(c, x + 0.3, y + 1.5, NAMES.get(name, name), IN, "right")
        words(c, x + 0.3, y + 0.6, "a cation of the family", OUT, "right")
        words(c, x + 6.2, y + 1.75, f"$N = {n:.2f}$", IN, "left")
        words(c, x + 6.2, y + 1.25, f"$s_\\mathrm{{N}} = {s:.2f}$", IN, "left")
        words(c, x + 6.2, y + 0.6, f"$E = {e:.2f}$", OUT, "left")
