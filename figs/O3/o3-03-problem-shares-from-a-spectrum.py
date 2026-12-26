"""O3, Chapter 3: problem shares from a spectrum."""

from _o3_03 import two_forms
from _o3_03_draw import FULL, page, axes, BACK, FULL_INK, GREY, measured, model, words, figure


@figure("o3-03-problem-shares-from-a-spectrum", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Seven points of a model: the mean splitting in hertz against the temperature. 10.8 at 150 kelvin, 10.0 at 200, "
            "9.4 at 250, 9.0 at 300, 8.4 at 400, 8.1 at 500 and 7.8 at 600. Lines at 12 for anti and 4 for gauche.")
def problem_shares_from_a_spectrum(c):
    page(c, FULL, 2.4)
    at = axes(c, (1.4, 11.6, 1.15, 5.4), (100, 650), (3, 13), [100, 200, 300, 400, 500, 600], [4, 6, 8, 10, 12], "temperature, K", "mean splitting, Hz")
    for v in range(4, 13):
        c.segment(at(100, v), at(650, v), color="light", width=0.5, layer=BACK)
    for v, name in ((12, "only anti"), (4, "only gauche")):
        c.segment(at(100, v), at(650, v), color=GREY, width=0.9, dash="dashed")
        words(c, 11.7, at(0, v)[1], name, "mutedtext", pos="right")
    for u in (150, 200, 250, 300, 400, 500, 600):
        measured(c, *at(u, 4 + 8 * two_forms(3.0, u)), colour=FULL_INK, r=0.09)
    model(c, 13.35, 5.75)
