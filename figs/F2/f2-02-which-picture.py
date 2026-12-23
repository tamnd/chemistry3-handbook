"""F2, Chapter 2, fig:lbl-which-picture. Check question: four labels whose pictures have been cut off."""

from _f2_label import card

from chb.figlib import FULL, figure

COLOURS = "real"

LABELS = [("A", ["Highly flammable", "liquid and vapour."]), ("B", ["Toxic", "if swallowed."]), ("C", ["May intensify fire;", "oxidiser."]),
          ("D", ["Causes skin", "irritation."])]


@figure("f2-02-which-picture", size=(FULL, 1.3), kind="drawing",
        alt="Four labels with an empty red diamond each. A: Highly flammable liquid and vapour. B: Toxic if swallowed. C: May intensify fire; "
            "oxidiser. D: Causes skin irritation.")
def which(c):
    c.view(0, 13.4, 0, 3.2)
    for i, (name, lines) in enumerate(LABELS):
        x = 0.05 + 3.36 * i
        card(c, x, 0.05, x + 3.2, 3.15)
        c.text((x + 0.35, 2.8), name, size="normalsize", gap=0)
        r, cx, cy = 0.85, x + 1.6, 2.15
        for k, colour in ((1.0, "#FF0000"), (0.841, "white")):
            c.path([(cx + k * r, cy), (cx, cy + k * r), (cx - k * r, cy), (cx, cy - k * r)], closed=True, fill=colour, color=None)
        for j, line in enumerate(lines):
            c.text((cx, 0.9 - 0.42 * j), line, gap=0)
