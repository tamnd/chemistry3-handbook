"""O3, Chapter 1: three views evidence."""

from _o3_01 import ESTER, FLAT, GREY, IN, flask, general, lines, page, way, words

from chb.figlib import FULL, figure


@figure("o3-01-three-views-evidence", size=(FULL, 2.15), aspect="auto", kind="three-views",
        alt="Three frames. (a) What you see: a flask with a pink liquid, and later the same flask with a nearly clear one. (b) What "
            "the particles do: a hydroxide ion near a molecule of ethyl ethanoate. (c) What the symbols say: the rate is k times "
            "the concentration of the ester times that of hydroxide.")
def three_views_evidence(c):
    page(c, FULL, 2.15)
    for k, t in enumerate(("(a) what you see", "(b) what the particles do", "(c) what the symbols say")):
        x = 0.15 + 4.5 * k
        c.rounded_rect(x, 0.75, x + 4.25, 5.3, 0.06, color=GREY, width=0.7)
        words(c, x + 2.12, 0.35, t)
    flask(c, 1.2, 1.75, 2.0, "#F472B6")
    way(c, 1.98, 2.7, 0.6)
    flask(c, 3.4, 1.75, 2.0, "#FDEFF6")
    words(c, 1.2, 1.3, "first")
    words(c, 3.4, 1.3, "later")
    d, at = general(c, ESTER, FLAT, 5.35, 2.3)
    general(c, "[OH-:2]", {2: (0, 0)}, 5.7, 4.3, colours={2: IN})
    words(c, 11.27, 3.55, "$r = k\\,[\\mathrm{ester}][\\mathrm{HO^-}]$")
    lines(c, 11.27, 2.3, ["both are used up,", "so the rate falls"], "mutedtext")
