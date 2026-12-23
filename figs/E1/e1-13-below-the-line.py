"""E1, Chapter 13, fig:cla-below-the-line. One cream with two lists that both follow the law."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, STEPS, WARN, note
from _e1_label import pack

from chb.figlib import FULL, figure

TOP = tuple(f"{k + 1}  {n}" for k, (n, _) in enumerate(STEPS))
LEFT = ("8  Phenoxyethanol", "9  Citric Acid", "10  Carbomer", "11  Rosa Damascena Flower Oil", "12  Mel (honey)", "13  ...")
RIGHT = ("8  Rosa Damascena Flower Oil", "9  Mel (honey)", "10  Phenoxyethanol", "11  Citric Acid", "12  Carbomer", "13  ...")


@figure("e1-13-below-the-line", size=(FULL, 3.45), kind="drawing",
        alt="Two packs of one cream. The first seven names are the same: Aqua, Glycerin, Caprylic/Capric Triglyceride, Cetearyl Alcohol, "
            "Butyrospermum Parkii Butter, Glyceryl Stearate, Panthenol. Then a dashed red line at 1 percent. On the left the preservative "
            "Phenoxyethanol comes eighth, and rose oil and honey stand eleventh and twelfth. On the right rose oil and honey come eighth and "
            "ninth, before the preservative.")
def lists(c):
    page(c, FULL, 3.45)
    for x, tail, marks in ((0.3, LEFT, (10, 11)), (7.0, RIGHT, (7, 8))):
        ends = pack(c, x, 0.75, 6.1, 7.75, "Cloud, face cream", TOP + tail, BACK_SIDE if x < 1 else FRONT, marks=marks)
        y = (ends[6][0][1] + ends[7][0][1]) / 2
        c.segment((x - 0.1, y), (x + 6.2, y), color=WARN, width=1.2, dash="dashed")
    note(c, 6.7, 0.3, r"red: the line at 1\,\%. After it the order is free.", "center", WARN)
