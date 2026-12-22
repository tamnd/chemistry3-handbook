"""F2, Chapter 13, fig:was-problem-label. A waste label with three gaps, for a problem."""

from _f2_13 import SOLVENT, words

from chb.figlib import FULL, figure

HAND = "#1B4F8A"


@figure("f2-13-problem-label", size=(0.9 * FULL, 2.35), kind="drawing",
        alt="A waste label. What is inside: EtOAc, hexane, org. rest. Hazards: four empty boxes, ignitable, corrosive, reactive, toxic. Who and where: nothing. Full since: nothing. Beside "
            "it stands: the bottle is half full.")
def label(c):
    c.view(0, 12.06, 0, 5.65)
    c.rounded_rect(0.4, 0.75, 11.66, 5.55, 0.12, fill="white", color=SOLVENT, width=1.8)
    c.polygon([(0.4, 4.7), (11.66, 4.7), (11.66, 5.5), (0.4, 5.5)], fill=SOLVENT, color=None)
    words(c, 6.03, 5.1, r"\textbf{HAZARDOUS WASTE}", color="white", size="small")
    for y in (3.7, 2.7, 1.7):
        c.segment((0.4, y), (11.66, y), width=0.6)
    words(c, 0.7, 4.2, "What is inside:", pos="right")
    words(c, 3.9, 4.2, r"\textit{EtOAc, hexane, org. rest}", pos="right", color=HAND)
    words(c, 0.7, 3.2, "Hazards:", pos="right")
    for i, name in enumerate(("ignitable", "corrosive", "reactive", "toxic")):
        x = 2.9 + 2.2 * i
        c.polygon([(x, 3.03), (x + 0.34, 3.03), (x + 0.34, 3.37), (x, 3.37)], width=0.9)
        words(c, x + 0.45, 3.2, name, pos="right")
    words(c, 0.7, 2.2, "Who and where:", pos="right")
    words(c, 0.7, 1.2, "Full since:", pos="right")
    words(c, 6.03, 0.3, "The bottle is half full.")
