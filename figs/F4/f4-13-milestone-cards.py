"""F4, Chapter 13, fig:wor-cards. Four lines for the drawing of ethyl ethanoate, judged by their keys (RDKit 2026.09.3). The
moving form is interactive/milestone-cards."""

from _f4_skel import cross, hook, skeleton
from _f4_world import COUNT, MARK, MINUS, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
LINES = (("CCOC(C)=O", "XEKOWRVHYACXOJ", True, "the same molecule"), ("CCC(=O)OC", "RJUFJBKOKNCXHH", False, "same formula, another molecule"),
         ("CC(=O)OCC", "XEKOWRVHYACXOJ", True, "the same, from the other end"), ("CCOCC", "RTZKZFJDLAIYFH", False, "another formula"))


@figure("f4-13-milestone-cards", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Left the skeletal formula of ethyl ethanoate with the start of its key, XEKOWRVHYACXOJ. Right four lines, each with the start of its "
            "key. CCOC(C)=O and CC(=O)OCC have the same key, with a hook. CCC(=O)OC has the same formula and another key, and CCOCC "
            "another formula, both with a cross.")
def milestone_cards(c):
    page(c, FULL, 2.2)
    c.fixed = 1.0
    c.rounded_rect(0.1, 0.1, 4.0, 5.45, 0.14, fill=tint(COUNT, 0.9), color=COUNT, width=1.2)
    skeleton(c, molecules.structure("structures/ethyl-acetate.yaml"), (2.05, 3.4), 0.85)
    c.text((2.05, 1.5), STRUT + "key", color="mutedtext")
    c.text((2.05, 1.0), STRUT + "XEKOWRVHYACXOJ", color=COUNT)
    for k, (line, key, good, words) in enumerate(LINES):
        y, colour = 4.22 - 1.373 * k, MARK if good else MINUS
        c.rounded_rect(4.3, y, 13.3, y + 1.23, 0.1, fill="white", color=colour, width=0.9)
        c.text((4.5, y + 0.86), STRUT + rf"\texttt{{{line}}}", pos="right", gap=0)
        c.text((8.1, y + 0.86), STRUT + key, pos="right", gap=0, color=colour)
        c.text((4.5, y + 0.34), STRUT + words, pos="right", gap=0, color="mutedtext")
        (hook if good else cross)(c, 12.8, y + 0.62)
