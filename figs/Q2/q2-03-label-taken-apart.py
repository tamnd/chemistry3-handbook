"""Q2, Chapter 3, fig:bas-label. Two names of sets, taken apart."""
from _q2_03 import FULL, GOOD, HYBRID, INK, STRUT, WAVE, WIDE, card, figure, lines, page, tint


@figure("q2-03-label-taken-apart", size=(FULL, 3.1), kind="drawing",
        alt="Two names in large letters, cut into pieces with a meaning for each. 6-31G*: 6 is one bundle of six bells for the inner shell; 3 is a bundle of three bells and 1 a single bell for each outer orbital; G stands for Gaussians; "
            "the star is the next higher kind on heavy atoms. aug-cc-pVTZ: aug adds wide functions, cc is made for correlation, p has higher kinds, p and d on hydrogen and d and f on oxygen, V means the outer shell is split, TZ means three functions for each outer orbital.")
def label(c):
    page(c, FULL, 3.1)

    def name(y, parts, marks):
        for word, x, w, colour, at, says in parts:
            card(c, x, y, x + w, y + 0.95, color=colour, fill=tint(colour, 0.88), width=1.1)
            c.text((x + w / 2, y + 0.47), STRUT + word, size="large", color=colour)
            c.path([(x + w / 2, y - 0.05), (x + w / 2, y - 0.32), (at, y - 0.62), (at, y - 0.78)], color=colour, width=0.8)
            lines(c, at, y - 1.08, *says, color=colour)
        for x, w in marks:
            c.text((x, y + 0.47), STRUT + w, size="large")

    name(6.5, [("6", 2.7, 0.9, INK, 1.3, ("inner shell: one", "bundle of 6 bells")), ("3", 4.3, 0.9, HYBRID, 4.45, ("outer shell: a", "bundle of 3 bells")),
                ("1", 5.4, 0.9, HYBRID, 7.15, ("and a single", "bell")), ("G", 6.5, 0.9, INK, 9.15, ("bell curves", "(Gaussians)")), ("*", 7.6, 0.9, GOOD, 11.9, ("a higher kind", "on heavy atoms"))], [(3.95, "-")])
    name(2.35, [("aug", 1.6, 1.6, WIDE, 1.35, ("one wide", "function of", "each kind")), ("cc", 3.7, 1.1, WAVE, 4.1, ("made for", "correlation")), ("p", 5.3, 0.9, GOOD, 6.45, ("higher kinds:", "p, d on H,", "d, f on O")),
                ("V", 6.35, 0.9, INK, 8.95, ("only the outer", "shell is split")), ("TZ", 7.4, 1.3, HYBRID, 11.8, ("triple zeta: three", "functions for each", "outer orbital"))], [(3.45, "-"), (5.05, "-")])
