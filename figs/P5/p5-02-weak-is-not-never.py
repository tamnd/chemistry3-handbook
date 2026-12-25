"""P5, Chapter 2, fig:jmp-weak. The areas of the bands of carbon monoxide from the lists of ExoMol, on a scale of powers of ten."""

from _p5_02 import FULL, GREY, SHAKE, figure, math, page, say, says

H = 3.0
BANDS = (("0 to 1", 1.032e-17, "1.03 × 10⁻¹⁷"), ("0 to 2", 7.66e-20, "7.66 × 10⁻²⁰"), ("0 to 3", 4.60e-22, "4.60 × 10⁻²²"), ("0 to 4", 1.64e-24, "1.64 × 10⁻²⁴"))
FOUR = (("0 to 1", 1.386e-26, "1.39 × 10⁻²⁶"), ("0 to 2", 1.12e-29, "1.12 × 10⁻²⁹"))
TOP, LOW = -16.0, -30.0


def x(a):
    return 2.6 + 8.6 * (math.log10(a) - LOW) / (TOP - LOW)


@figure("p5-02-weak-is-not-never", size=(FULL, H), kind="graph",
        alt="Six level bars on a scale of powers of ten from 10 to the minus 30 to 10 to the minus 16. By the dipole: 0 to 1 is the longest, 0 to 2, 0 to 3 and 0 to 4 are shorter by about two steps each time. By the quadrupole: 0 to 1 at 10 to the minus 26 and 0 to 2 at 10 to the minus 29.")
def draw(c):
    page(c, FULL, H)
    for e in range(int(LOW), int(TOP) + 1, 2):
        c.segment((x(10.0 ** e), 1.25), (x(10.0 ** e), 7.05), color="light", width=0.6)
        say(c, x(10.0 ** e), 0.95, f"$10^{{{e}}}$", pos="center", size="footnotesize")
    c.segment((x(10 ** LOW), 1.25), (x(10 ** TOP), 1.25), width=0.9)
    y = 6.55
    for title, rows, colour, dash in (("by the dipole", BANDS, SHAKE, "solid"), ("by the quadrupole", FOUR, GREY, "dashed")):
        for k, (name, a, words) in enumerate(rows):
            c.segment((x(10 ** LOW), y), (x(a), y), color=colour, width=5, dash=dash)
            say(c, 2.45, y, name, pos="left")
            say(c, x(a) + 0.12, y, words, color=colour)
            if k == 0:
                say(c, 0.1, y + 0.45, title, color=colour, size="footnotesize")
            y -= 0.78
        y -= 0.45
    say(c, 0.1, 0.4, "area for one molecule, cm", color="mutedtext")
    says(c, 13.3, 0.4, "calculated, list of ExoMol")
