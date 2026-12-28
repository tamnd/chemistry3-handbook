"""B3, milestone page, fig:b3-gene-to-mass. The six stations from the gene to a mass, with empty lines for the numbers of the reader."""

from _b3 import DNA, GREY, PROTEIN, RNA, STRUT, page, tint
from chb.figlib import FULL, figure

STATIONS = [("the gene", "", "1431", "letters", DNA), ("the message", "take two pieces out", "", "letters", RNA), ("its text", "from ATG to TAG", "", "letters", RNA),
            ("the chain", "three letters a word", "", "amino acids", PROTEIN), ("the hormone", "take 24 and 35 away", "", "amino acids", PROTEIN),
            ("its mass", "add up, three bridges", "", "g/mol", PROTEIN)]
WIDE, HIGH, GAP = 3.85, 1.95, 0.85


@figure("b3-00-gene-to-mass", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Six boxes joined by arrows. The gene: 1431 letters. The message, when two pieces are taken out: an empty line for its letters. Its text from ATG to TAG: an empty line. "
            "The chain, three letters a word: an empty line for its amino acids. The hormone, when 24 and 35 amino acids are away: an empty line. Its mass, added up with three bridges closed: an empty line in grams for each mole.")
def way(c):
    page(c, FULL, 2.0)
    at = []
    for k, (name, how, many, unit, ink) in enumerate(STATIONS):
        column = k if k < 3 else 5 - k                          # the second row runs back
        x, y = 0.1 + column * (WIDE + GAP), 2.8 if k < 3 else 0.15
        at.append((x, y))
        c.rounded_rect(x, y, x + WIDE, y + HIGH, 0.12, fill=tint(ink, 0.93), color=ink, width=1.0)
        c.text((x + 0.2, y + 1.55), STRUT + rf"\textbf{{{name}}}", pos="right", color=ink, gap=0)
        c.text((x + 0.2, y + 1.03), STRUT + how, pos="right", size="small", color="mutedtext", gap=0)
        if many:
            c.text((x + 0.2, y + 0.42), STRUT + rf"\textbf{{{many}}} {unit}", pos="right", gap=0)
        else:
            c.segment((x + 0.2, y + 0.25), (x + 1.75, y + 0.25), color=GREY, width=0.9)
            c.text((x + 1.85, y + 0.42), STRUT + unit, pos="right", gap=0)
    for k in range(5):
        (x, y), (u, v) = at[k], at[k + 1]
        if y == v:
            right = u > x
            c.arrow((x + WIDE + 0.12 if right else x - 0.12, y + HIGH / 2), (u - 0.12 if right else u + WIDE + 0.12, y + HIGH / 2), color="ink", width=1.3)
        else:
            c.arrow((x + WIDE / 2, y - 0.08), (x + WIDE / 2, v + HIGH + 0.08), color="ink", width=1.3)
