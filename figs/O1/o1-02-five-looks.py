"""O1, Chapter 2, fig:drw-five-looks. The five looks as a ladder: a question, and what the answer tells you."""

from _o1_02 import STRUT, number, page, tint
from chb.figlib import FULL, figure

H = 2.95
ROWS = (("groups", "Where is a letter, or a double line outside a flat ring?", "where something can happen"),
        ("charges", "Is there a plus or a minus?", "whether water pulls it in"),
        ("frame", "Flat rings, other rings, chains?", "stiff or loose, and what else is oily"),
        ("hands", "Which corners have four different neighbours?", "whether a mirror molecule exists"),
        ("size", "How many atoms without the hydrogens?", "a guess at the pull between two of them"))
INKS = ("#BE123C", "#B45309", "#0F6868", "#1D4ED8", "#475569")


@figure("o1-02-five-looks", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five steps from top to bottom, each with a question and what its answer tells. 1 groups. 2 charges. 3 frame. 4 hands. 5 size.")
def five_looks(c):
    page(c, FULL, H)
    h, top = 1.18, 6.75
    c.text((3.05, 7.12), STRUT + "the question", pos="right", color="mutedtext", gap=0)
    c.text((12.95, 7.12), STRUT + "what the answer tells", pos="left", color="mutedtext", gap=0)
    for k, (word, ask, tell) in enumerate(ROWS):
        y1 = top - k * (h + 0.12)
        x = 0.25 + 0.0 * k
        c.rounded_rect(x, y1 - h, 13.2, y1, 0.14, fill=tint(INKS[k], 0.9), color=INKS[k], width=0.9)
        number(c, (x + 0.45, y1 - h / 2), k + 1, INKS[k], 0.25)
        c.text((x + 0.9, y1 - h / 2), STRUT + rf"\textbf{{{word}}}", pos="right", color=INKS[k], gap=0)
        c.text((3.05, y1 - 0.38), STRUT + ask, pos="right", gap=0)
        c.text((12.95, y1 - 0.84), STRUT + tell, pos="left", color="mutedtext", gap=0)
