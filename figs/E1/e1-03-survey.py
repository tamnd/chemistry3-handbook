"""E1, Chapter 3, fig:tee-survey. How many of 564 pupils agreed with four sentences."""

from _e1 import page, tint
from _e1_03 import STRUT

from chb.figlib import FULL, figure

ROWS = (("Sugar can lead to decay.", 76.6), ("Bacteria are the main cause of decay.", 41.5), ("Plaque is made of bacteria on the tooth.", 5.3), ("Paste with fluoride helps against decay.", 3.7))


@figure("e1-03-survey", size=(FULL, 2.15), kind="graph",
        alt="Four bars. Sugar can lead to decay: 76.6 percent agreed. Bacteria are the main cause: 41.5 percent. Plaque is made of bacteria on the tooth: 5.3 percent. Paste with fluoride helps: "
            "3.7 percent.")
def survey(c):
    page(c, FULL, 2.15)
    x0, w = 6.9, 4.9
    for k, (words, v) in enumerate(ROWS):
        y = 4.75 - 1.05 * k
        c.text((6.7, y), STRUT + words, pos="left", gap=0)
        c.rounded_rect(x0, y - 0.27, x0 + w, y + 0.27, 0.03, color="light", width=0.6, fill=tint("#6B7280", 0.88))
        c.rounded_rect(x0, y - 0.27, x0 + w * v / 100, y + 0.27, 0.03, color="#0F6868", width=0.6, fill="#0F6868")
        c.text((x0 + w + 0.15, y), STRUT + f"{v} \\%", pos="right", gap=0)
    for t in (0, 50, 100):
        c.segment((x0 + w * t / 100, 1.12), (x0 + w * t / 100, 1.24), color="ink", width=0.7)
        c.text((x0 + w * t / 100, 0.8), STRUT + str(t))
    c.segment((x0, 1.24), (x0 + w, 1.24), color="ink", width=0.7)
    c.text((x0 + w / 2, 0.28), STRUT + "agreed, percent of the pupils")
