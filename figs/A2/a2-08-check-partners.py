"""A2, Chapter 8, fig:cpl-check-partners. Five signals with their steps and areas, for the check."""

from _a2_08 import FULL, PROTON, STRUT, bars, figure, page, row, tag

HZ = 0.13
FIVE = ((1.75, "A", 3, 7.1, 2, "4.12"), (4.85, "B", 2, 6.0, 2, "3.60"), (7.55, "C", 2, 6.0, 2, "2.55"), (9.65, "D", 0, 0, 3, "2.10"), (11.9, "E", 2, 7.1, 3, "1.24"))


@figure("a2-08-check-partners", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Five signals with letters. A at 4.12 ppm has four lines, a step of 7.1 Hz and the area 2. B at 3.60 and C at 2.55 ppm have three lines each, a step "
            "of 6.0 Hz and the area 2. D at 2.10 ppm is a single line with the area 3. E at 1.24 ppm has three lines, 7.1 Hz and the area 3.")
def five(c):
    page(c, FULL, 2.55)
    c.segment((0.2, 2.35), (13.2, 2.35), color="ink", width=0.7)
    for x, letter, n, j, area, shift in FIVE:
        bars(c, x - n * j * HZ / 2, j * HZ, 2.35, row(n), 2.6, PROTON, 2.6)
        tag(c, x, 5.75, letter, r=0.28)
        for y, words in ((1.9, shift + " ppm"), (1.3, f"{j:.1f} Hz" if n else "no step"), (0.7, f"{area}H")):
            c.text((x, y), STRUT + words)
