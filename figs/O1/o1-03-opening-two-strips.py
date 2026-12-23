"""O1, Chapter 3, fig:whe-opening. Two strips of indicator paper, after a drop of vinegar and after a drop of ethanol in water."""

from _o1_03 import page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.0
DRY, RED = "#E9C46A", "#D1495B"              # the paper, and the paper in vinegar


@figure("o1-03-opening-two-strips", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two strips of yellow indicator paper beside two small glasses with a clear liquid. The end of the strip from the glass of vinegar is red. "
            "The end of the strip from the glass of ethanol in water is wet and still yellow.")
def opening(c):
    page(c, FULL, H)
    for x, name, formula, wet, drink in ((0.7, "vinegar", r"$\mathrm{CH_3COOH}$ in water", RED, "#F6F0DC"),
                                         (7.2, "ethanol", r"$\mathrm{CH_3CH_2OH}$ in water", "#DDB452", "#EDF2F5")):
        c.polygon([(x + 0.12, 1.3), (x + 1.28, 1.3), (x + 1.4, 2.6), (x, 2.6)], fill=drink, color=None)
        c.path([(x - 0.12, 3.9), (x + 0.12, 1.3), (x + 1.28, 1.3), (x + 1.52, 3.9)], width=1.1)
        c.segment((x, 2.6), (x + 1.4, 2.6), color="muted", width=0.6)
        c.rounded_rect(x + 2.0, 2.2, x + 5.2, 3.0, 0.06, fill=tint(DRY, 0.35), color="muted", width=0.8)
        c.rounded_rect(x + 2.0, 2.2, x + 3.3, 3.0, 0.06, fill=wet, color="muted", width=0.8)
        words(c, x + 2.65, 3.4, "wet", "mutedtext")
        words(c, x + 4.3, 3.4, "dry", "mutedtext")
        words(c, x + 2.5, 0.8, name)
        words(c, x + 2.5, 0.3, formula)
