"""O2, Chapter 8, fig:mic-by-moves. The two dozen in four heaps, by the first letter of the word."""

from _o2_08 import FULL, figure, page, panel, say, word
from _o2_sheet import INK, WORDS, cage, tell, tint

H = 2.86
NAMES = {1: "hydrate", 2: "hemiacetal", 3: "acetal", 4: "acetal, back", 5: "imine", 6: "enamine", 7: "imine, back", 8: "hydride", 9: "alcohol",
         10: "alcohol, tertiary", 11: "ylide", 12: "anhydride", 13: "ester, with acid", 14: "ester, cut", 15: "amide", 16: "amide, cut",
         17: "enol", 18: "longer ketone", 19: "aldol", 20: "enone", 21: "3-oxo ester", 22: "chain of fat", 23: "thiol, far", 24: "Michael"}
HEAPS = (("A", (0.05, 3.36, 13.41, 7.21), (0, 4.45, 9.0), "something attacks first"), ("H", (0.05, 0.05, 8.1, 3.24), (0, 3.7), "a proton leaves carbon first"),
         ("L", (8.23, 1.37, 13.41, 3.24), (0,), "something leaves first"), ("E", (8.23, 0.05, 13.41, 1.25), (0,), "an enolate from the start"))


@figure("o2-08-sheet-by-moves", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four boxes, one for each first letter, with the numbers of the places, a short name and the word. The large blue box A holds fifteen: 1, 2, 5 to 16 and 23. The purple box H holds six: 17 to 21 and 24. The orange box L holds two, 3 and 4. The green box E holds one, 22.")
def heaps(c):
    page(c, FULL, H)
    for letter, (x0, y0, x1, y1), cols, title in HEAPS:
        colour = INK[letter]
        panel(c, x0, y0, x1, y1, fill=tint(colour, 0.94))
        mine = [k for k in WORDS if WORDS[k][0] == letter]
        word(c, [letter], x0 + 0.42, y1 - 0.37, 0.22)
        say(c, x0 + 0.8, y1 - 0.37, title, colour, "right")
        say(c, x1 - 0.2, y1 - 0.37, r"\textbf{" + str(len(mine)) + "}", colour, "left")
        rows = -(-len(mine) // len(cols))
        for n, k in enumerate(mine):
            col, row = n // rows, n % rows
            x, y = x0 + 0.42 + cols[col], y1 - 0.9 - 0.65 * row
            cage(c, x, y, k)
            say(c, x + 0.35, y, NAMES[k], "ink", "right")
            tell(c, k, (x0 + cols[col + 1] if col + 1 < len(cols) else x1) - 0.2, y)
