"""T4, Chapter 4, check of Section 4. Three advertisements for a catalyst, all invented."""

from _t4_04 import FULL, figure, page, panel, says, words

H = 1.95
CLAIMS = (("A", ["At 450 °C and 200 bar", "it is twice as fast", "as yours."]), ("B", ["At 450 °C and 200 bar", "it ends at 40 percent", "of ammonia, not at 23."]),
          ("C", ["It is as fast at 400 °C", "as yours at 450 °C. So you", "end with more ammonia."]))


@figure("t4-04-check-three-claims", size=(FULL, H), kind="drawing",
        alt="Three cards with invented advertisements. A: at 450 degrees and 200 bar it is twice as fast as yours. B: at 450 degrees and 200 bar it ends at 40 percent of ammonia, not at 23. C: it is as fast at 400 degrees as yours at 450, so you end with more ammonia.")
def way(c):
    page(c, FULL, H)
    for k, (name, lines) in enumerate(CLAIMS):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.7, x + 4.25, 4.8, "Catalyst " + name)
        words(c, x + 2.12, 2.6, lines, line=0.5)
    says(c, 13.3, 0.3, "invented advertisements")
