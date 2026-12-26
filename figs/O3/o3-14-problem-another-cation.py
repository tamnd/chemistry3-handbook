"""O3, Chapter 14: problem another cation."""

from _o3_14_draw import FULL, page, words, figure


@figure("o3-14-problem-another-cation", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Two rows of sticks on one scale from 160 to 80 ppm. At minus 135 degrees Celsius there is one stick for nine "
            "carbon atoms at 118.5 ppm. At minus 150 degrees Celsius there are two sticks: three carbon atoms at 152 ppm and "
            "six at 101 ppm.")
def problem_another_cation(c):
    page(c, FULL, 2.6)
    at = lambda p: 12.9 - (p - 80) / 80 * 10.4
    for y, say, row in ((4.15, "$-135$ °C", ((118.5, 9, "118.5"),)), (1.3, "$-150$ °C", ((152.0, 3, "152"), (101.0, 6, "101")))):
        c.segment((at(160), y), (at(80), y), color="ink", width=0.8)
        words(c, 0.1, y + 0.6, say, pos="right")
        for p, n, t in row:
            h = 0.18 * n
            c.segment((at(p), y), (at(p), y + h), color="ink", width=3.0)
            words(c, at(p), y + h + 0.3, f"{t} ({n} C)")
    for p in range(80, 161, 20):
        c.segment((at(p), 1.3), (at(p), 1.18), color="ink", width=0.7)
        words(c, at(p), 0.9, str(p), "mutedtext")
    words(c, at(120), 0.35, "shift in ppm")
