"""E1, Chapter 2, fig:hai-perm-label. An invented pack for waves at home with its warnings, and what each of them says."""

from _e1 import page
from _e1_02 import STRUT
from _e1_label import pack

from chb.figlib import FULL, figure

LINES = (("Contains thioglycolate", "some skin reacts to it"), ("Follow the instructions", "also for the time"), ("Keep out of reach of children", "a locked place"),
         ("Avoid contact with eyes", "it is a base"), ("In the event of contact with eyes,", "do not wait"), ("rinse immediately with plenty of water", None), ("and seek medical advice", None),
         ("Wear suitable gloves", "skin has sulfur bridges too"))


@figure("e1-02-label-of-a-perm", size=(FULL, 2.25), kind="drawing",
        alt="An invented pack for waves with its warnings: it contains thioglycolate, follow the instructions, keep out of reach of children, avoid contact "
            "with eyes, rinse immediately with plenty of water and seek medical advice, wear suitable gloves. Beside each line stands what it is good for.")
def label(c):
    page(c, FULL, 2.25)
    ends = pack(c, 0.2, 0.2, 7.0, 5.3, "Waves at home", [a for a, _ in LINES], head="Warnings:", kind="box", colour="#BE123C")
    for (_, why), (_left, (x, y)) in zip(LINES, ends, strict=True):
        if why is None:
            continue
        c.segment((x + 0.15, y), (7.75, y), color="muted", width=0.6)
        c.text((7.9, y), STRUT + why, pos="right", gap=0)
