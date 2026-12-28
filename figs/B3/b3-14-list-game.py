"""B3, Chapter 14, fig:cpr-list-game. The cards of the paper lab and the strips that they fit to; all letters are invented."""

from _b3 import DNA, RIGHT, RNA, WRONG, page, tint
from _b3_01 import words
from _b3_14 import row
from chb.figlib import FULL, figure

ORANGE = "#B45309"
CARDS = ("CGCTCTCA", "ACATCAGT", "CTGGGATA", "AACACGTA", "CCTAGTCG")
STRIPS = (("B", 0, "CCACGCTCTCACGGTGATATGTTG", "cut", WRONG), ("A", 3, "AAGTGAAACACGTAGGGTAATGAC", "cut", WRONG), ("C", 2, "TTGCAGTCCTGCGATACGGGTATG", "one wrong letter", ORANGE),
          ("F", 4, "GAGCGGCGTAGACGTGGAGTGCAC", "two wrong letters", ORANGE), ("D", 1, "GAGTGGTTCCACATCAGTTCACTT", "no GG behind it", RIGHT))
PITCH = 0.32


@figure("b3-14-list-game", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Five strips of 24 letters, each with the card that fits it best above its place. Card 1 fits strip B with GG behind it, and card 4 fits strip A in the same way. Card 3 differs from strip C in one red letter, and card 5 from strip F in two. Card 2 fits strip D, but behind the place stand TCA and no GG.")
def list_game(c):
    page(c, FULL, 2.75)
    for j, (name, card, text, end, ink) in enumerate(STRIPS):
        y, x = 5.9 - 1.33 * j, 1.0
        at = min(range(17), key=lambda i: (sum(a != b for a, b in zip(CARDS[card], text[i:i + 8], strict=True)), i))
        bad = {k for k in range(8) if CARDS[card][k] != text[at + k]}
        words(c, x - 0.25, y, name, "left")
        fills = dict.fromkeys(range(at, at + 8), tint(DNA, 0.86)) | {at + k: tint(WRONG, 0.68) for k in bad}
        if text[at + 9:at + 11] == "GG":
            fills |= dict.fromkeys((at + 9, at + 10), "#FDE7C8")
        row(c, x, y, text, PITCH, 0.4, fills=fills)
        row(c, x + at * PITCH, y + 0.5, CARDS[card], PITCH, 0.4, fills=dict.fromkeys(range(8), tint(RNA, 0.86)) | {k: tint(WRONG, 0.68) for k in bad}, line=RNA)
        words(c, x + at * PITCH - 0.15, y + 0.5, f"card {card + 1}", "left", RNA)
        words(c, x + 24 * PITCH + 0.35, y, end, "right", ink)
