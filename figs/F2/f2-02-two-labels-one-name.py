"""F2, Chapter 2, fig:lbl-two-labels. The vinegar of the kitchen and a laboratory bottle with the same name on them."""

from _f2_label import BROWN, bottle, card, left, pictures

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-two-labels-one-name", size=(FULL, 3.0), kind="drawing",
        alt="Two bottles. The label of the first says: vinegar, acetic acid in water, 5 % acidity, 500 mL. The label of the second says: "
            "acetic acid, undiluted, CAS 64-19-7, 1 L. It has two red diamonds, a flame and a corrosion sign, the word Danger, and the lines "
            "Flammable liquid and vapour, Causes severe skin burns and eye damage.")
def two_labels(c):
    c.view(0, 13.4, 0, 7.6)
    bottle(c, 3.2, 0.1, 6.0, 6.9, neck=0.2, cap=0.55, k=0.86)
    bottle(c, 10.1, 0.1, 6.3, 6.9, neck=0.26, cap=0.55, colour=BROWN, k=0.45)
    card(c, 0.45, 0.35, 5.95, 4.65)
    left(c, 0.7, 4.2, "Vinegar", size="Large")
    left(c, 0.7, 3.5, ["acetic acid in water", r"5 \% acidity"], size="normalsize", step=0.5)
    left(c, 0.7, 0.7, "500 mL")
    card(c, 7.2, 0.35, 13.0, 4.65)
    left(c, 7.4, 4.2, "Acetic acid", size="Large")
    left(c, 7.4, 3.65, "undiluted, 1 L, CAS 64-19-7")
    pictures(c, 7.35, 2.65, 0.7, ["GHS02", "GHS05"])
    left(c, 10.6, 2.65, "Danger", size="Large")
    left(c, 7.4, 1.6, ["Flammable liquid and vapour.", "Causes severe skin burns", "and eye damage."])
