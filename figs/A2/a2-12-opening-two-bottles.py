"""A2, Chapter 12, fig:hnd-opening. The two carvones on both sides of a mirror, and two bottles with one label."""

from _a2_12 import FULL, bottle, carvones, figure, models, page, tint, words

COLOURS = "real"


@figure("a2-12-opening-two-bottles", size=(FULL, 3.2), aspect="auto", kind="molecule-3d",
        alt="Above, a model of a molecule and its mirror image on both sides of an upright mirror. Below each model stands a brown bottle. Both labels have the one "
            "word carvone, and a question mark stands beside each bottle.")
def opening(c):
    page(c, FULL, 3.2)
    m = 2.54 * FULL / 2
    r, s, xyz, back = carvones()
    models.molecule(c, r, scale=0.55, at=(m - 3.3, 5.5), xyz=xyz)
    models.molecule(c, s, scale=0.55, at=(m + 3.3, 5.5), xyz=back)
    c.path([(m - 0.05, 0.3), (m + 0.05, 0.3), (m + 0.05, 7.9), (m - 0.05, 7.9)], closed=True, fill=tint("#1D4ED8", 0.7), color="muted", width=0.6)
    words(c, m - 0.3, 3.35, "mirror", "mutedtext", pos="left")
    for k in (-1, 1):
        bottle(c, m + 3.3 * k, 0.3, "carvone", 1.05)
        words(c, m + 5.0 * k, 1.2, "?", "#BE123C", size="Large")
