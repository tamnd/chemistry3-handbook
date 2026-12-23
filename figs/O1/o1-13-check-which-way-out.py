"""O1, Chapter 13, fig:oxy-check-way. Four alcohols and four aims, for the check question."""

from _o1_13 import page, shape, way, words

from chb.figlib import FULL, figure

H = 2.3
FOUR = (("butan-2-ol-r", "2-bromobutane-s", r"(\textit{R})", r"(\textit{S})"), ("2-methylpropan-2-ol", "2-methylpropene", "", ""),
        ("butan-1-ol", "1-chlorobutane", "", ""), ("butan-2-ol-r", "2-methoxybutane-s", r"(\textit{R})", r"(\textit{S})"))


@figure("o1-13-check-which-way-out", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four lines from an alcohol to an aim, with a question mark over each arrow. 1: (R)-butan-2-ol to (S)-2-bromobutane. 2: 2-methylpropan-2-ol to "
            "2-methylpropene. 3: butan-1-ol to 1-chlorobutane. 4: (R)-butan-2-ol to (S)-2-methoxybutane.")
def check_which_way_out(c):
    page(c, FULL, H)
    for k, (a, b, s, t) in enumerate(FOUR):
        x, y = 0.25 + 6.85 * (k % 2), 4.55 - 2.9 * (k // 2)
        words(c, x, y + 0.9, f"{k + 1}", "accent", "right")
        shape(c, a, x + 1.55, y, bond=0.62)
        way(c, x + 3.1, y, 0.8, above="?")
        shape(c, b, x + 5.1, y, bond=0.62)
        words(c, x + 1.55, y - 1.1, s, "mutedtext")
        words(c, x + 5.1, y - 1.1, t, "mutedtext")
    c.segment((6.73, 0.2), (6.73, 5.7), color="light", width=0.8)
