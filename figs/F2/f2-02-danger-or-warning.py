"""F2, Chapter 2, fig:lbl-danger-or-warning. One label with each of the two signal words."""

from _f2_label import card, left, pictures

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-danger-or-warning", size=(FULL, 1.65), kind="drawing",
        alt="Two labels. Ethanol: flame, Danger, Highly flammable liquid and vapour. Dichloromethane: health hazard, Warning, Suspected of "
            "causing cancer.")
def danger_warning(c):
    c.view(0, 13.4, 0, 4.15)
    for x, name, code, word, say in ((0.1, "Ethanol", "GHS02", "Danger", "Highly flammable liquid and vapour."),
                                     (6.85, "Dichloromethane", "GHS08", "Warning", "Suspected of causing cancer.")):
        card(c, x, 0.05, x + 6.45, 4.1)
        left(c, x + 0.35, 3.6, name, size="Large")
        pictures(c, x + 0.3, 1.98, 1.05, [code])
        left(c, x + 2.9, 1.98, word, size="LARGE")
        left(c, x + 0.35, 0.5, say)
