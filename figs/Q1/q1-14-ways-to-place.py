"""Q1, Chapter 14, fig:mis-ways-to-place. Two electrons in two orbitals make 4 ways; four electrons in four orbitals make 6 times 6."""

from itertools import combinations

from _q1_14 import FULL, INK, MINUS, PLUS, WALL, page, spin, text, ways

from chb.figlib import figure

H = 3.0
assert ways(2, 2) == 4 and ways(4, 4) == 36


@figure("q1-14-ways-to-place", size=(FULL, H), kind="drawing",
        alt="Left four small ladders of two levels with one arrow up and one arrow down, in all four ways. Right six ladders of four levels with two arrows up, and below them six ladders with two arrows down. The words are 2 times 2 is 4 and 6 times 6 is 36.")
def place(c):
    page(c, FULL, H)
    top = 6.95
    text(c, 2.2, top, "2 electrons, 2 orbitals", INK, size="small")
    text(c, 9.0, top, "4 electrons, 4 orbitals", INK, size="small")
    for i, (u, d) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
        x, y = 1.25 + 1.9 * (i % 2), 4.35 - 2.35 * (i // 2)
        for j in (0, 1):
            c.segment((x - 0.42, y + 0.95 * j), (x + 0.42, y + 0.95 * j), color=INK, width=1.3)
        spin(c, x - 0.16, y + 0.95 * u + 0.02, True, 0.3, 1.2, PLUS)
        spin(c, x + 0.16, y + 0.95 * d + 0.02, False, 0.3, 1.2, MINUS)
    text(c, 2.2, 0.55, r"$2 \times 2 = 4$", INK, size="small")
    c.segment((4.45, 0.5), (4.45, 7.0), color=WALL, width=0.6, dash="dotted")
    for row, up in enumerate((True, False)):
        y = 4.15 - 2.85 * row
        for i, two in enumerate(combinations(range(4), 2)):
            x = 6.0 + 1.25 * i
            for j in range(4):
                c.segment((x - 0.36, y + 0.62 * j), (x + 0.36, y + 0.62 * j), color=INK, width=1.1)
            for j in two:
                spin(c, x, y + 0.62 * j + 0.02, up, 0.25, 1.2, PLUS if up else MINUS)
        text(c, 5.55, y + 0.93, "up" if up else "down", PLUS if up else MINUS, "left", gap=2)
    text(c, 9.1, 0.55, r"$6 \times 6 = 36$", INK, size="small")
