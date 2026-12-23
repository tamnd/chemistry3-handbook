"""E1, Chapter 2, fig:hai-perm-label. An invented pack for waves at home with its warnings, and what each of them says."""

from _e1 import page
from _e1_02 import STRUT
from _e1_label import pack

from chb.figlib import FULL, figure

LINES = (("Contains thioglycolate.", "can make skin react"), ("Follow the instructions.", "the time is part of them"), ("Keep out of reach of children.", "a high or locked place"),
         ("Avoid contact with eyes.", "a base hurts them fast"), ("In the event of contact, rinse", "with much water, for long,"), ("at once and seek medical advice.", "and take the pack along"), ("Wear suitable gloves.", "the skin has sulfur too"))


@figure("e1-02-label-of-a-perm", size=(FULL, 2.15), kind="drawing",
        alt="An invented pack for waves with seven lines of warnings: it contains thioglycolate, follow the instructions, keep out of reach of children, avoid contact "
            "with eyes, rinse at once and seek medical advice, wear suitable gloves. Beside each line stands what it is good for.")
def label(c):
    page(c, FULL, 2.15)
    ends = pack(c, 0.2, 0.2, 6.6, 5.0, "Waves at home", [a for a, _ in LINES], head="Warnings:", kind="box", colour="#BE123C")
    for (_, why), (_left, (x, y)) in zip(LINES, ends, strict=True):
        c.segment((x + 0.15, y), (7.4, y), color="muted", width=0.6)
        c.text((7.55, y), STRUT + why, pos="right", gap=0)
