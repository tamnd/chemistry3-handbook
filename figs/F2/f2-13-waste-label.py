"""F2, Chapter 13, fig:was-label. A waste label with everything on it that the law of the United States and a colleague ask for."""

from _f2_01 import number
from _f2_13 import SOLVENT, words

from chb.figlib import FULL, figure

HAND = "#1B4F8A"


@figure("f2-13-waste-label", size=(FULL, 2.75), kind="drawing",
        alt="A waste label with five numbered parts. 1: the words hazardous waste, solvents without halogen. 2: what is inside, in full words, with shares: acetone about 70 percent, "
            "ethanol about 25 percent, water about 5 percent. 3: four boxes for the hazards; ignitable is ticked, corrosive, reactive and toxic are not. 4: who and where, laboratory 2, "
            "group of Linh. 5: full since, still empty.")
def label(c):
    c.view(0, 13.4, 0, 6.15)
    c.rounded_rect(1.1, 0.15, 12.3, 6.0, 0.12, fill="white", color=SOLVENT, width=1.8)
    c.polygon([(1.1, 5.15), (12.3, 5.15), (12.3, 5.95), (1.1, 5.95)], fill=SOLVENT, color=None)
    words(c, 6.7, 5.55, r"\textbf{HAZARDOUS WASTE} \quad solvents without halogen", color="white", size="small")
    words(c, 1.4, 4.7, "What is inside:", pos="right")
    for i, (name, share) in enumerate((("acetone", "about 70 \\%"), ("ethanol", "about 25 \\%"), ("water", "about 5 \\%"))):
        words(c, 4.7, 4.7 - 0.48 * i, r"\textit{" + name + "}", pos="right", color=HAND)
        words(c, 7.4, 4.7 - 0.48 * i, r"\textit{" + share + "}", pos="right", color=HAND)
    c.segment((1.1, 3.3), (12.3, 3.3), width=0.6)
    words(c, 1.4, 2.8, "Hazards:", pos="right")
    for i, name in enumerate(("ignitable", "corrosive", "reactive", "toxic")):
        x = 3.6 + 2.2 * i
        c.polygon([(x, 2.63), (x + 0.34, 2.63), (x + 0.34, 2.97), (x, 2.97)], width=0.9)
        words(c, x + 0.45, 2.8, name, pos="right")
    c.path([(3.62, 2.82), (3.75, 2.66), (4.05, 3.12)], color=HAND, width=1.8)
    c.segment((1.1, 2.3), (12.3, 2.3), width=0.6)
    words(c, 1.4, 1.8, "Who and where:", pos="right")
    words(c, 4.7, 1.8, r"\textit{Linh's group, laboratory 2, bench 4}", pos="right", color=HAND)
    c.segment((1.1, 1.3), (12.3, 1.3), width=0.6)
    words(c, 1.4, 0.75, "Full since:", pos="right")
    c.segment((4.7, 0.55), (8.2, 0.55), width=0.6, dash="dotted")
    for n, y in ((1, 5.55), (2, 4.22), (3, 2.8), (4, 1.8), (5, 0.75)):
        number(c, (0.55, y), n)
