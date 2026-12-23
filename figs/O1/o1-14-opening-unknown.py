"""O1, Chapter 14, fig:map-opening. An unknown molecule, a partner that you know, and an empty page."""

from _o1_14 import mol, page, plus, way, words

from chb.figlib import FULL, figure

H = 1.5


@figure("o1-14-opening-unknown", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left a chain of four carbon atoms with an OH group at one end and a bromine atom at the other. Beside it "
            "the hydroxide ion and an arrow. On the right there is an empty page with a question mark.")
def opening(c):
    page(c, FULL, H)
    d = mol(c, "4-bromobutan-1-ol", 0.4, 1.9, 0.95)
    plus(c, d.box[2] + 0.45, 1.9)
    o = mol(c, "hydroxide", d.box[2] + 0.95, 1.9, 0.95)
    x = way(c, o.box[2] + 0.35, 1.9, 1.1)
    c.rounded_rect(x + 0.4, 0.35, 12.9, 3.45, 0.06, fill="white", color="muted", width=1.0)
    words(c, (x + 0.4 + 12.9) / 2, 1.9, "?", "mutedtext")
