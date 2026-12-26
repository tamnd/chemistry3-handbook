"""O3, Chapter 14: spectra while it cools."""

from _o3_14 import sticks
from _o3_14_draw import FULL, page, B, lines, words, figure


@figure("o3-14-spectra-while-it-cools", size=(FULL, 3.1), aspect="auto", kind="spectrum",
        alt="Two rows of sticks on one scale from 140 to 0 ppm. At minus 80 degrees Celsius there are three sticks: 91 ppm "
            "for atoms 1, 2 and 6, 37 ppm for atom 4, and 30 ppm for atoms 3, 5 and 7. At minus 159 degrees Celsius: 121 ppm "
            "for 1 and 2, about 35 for 3, 7 and 4, and 20 for 5 and 6.")
def spectra_while_it_cools(c):
    page(c, FULL, 3.1)
    at = lambda p: 12.7 - p / 140 * 10.6
    high = {1: 0.55, 2: 1.0, 3: 1.45}
    for y, t in ((4.75, -80), (1.45, -159)):
        c.segment((at(140), y), (at(0), y), color="ink", width=0.8)
        lines(c, 0.1, y + 0.75, [f"$-{abs(t)}$ °C"], "ink", "right")
        for ppm, who in sticks()[t]:
            n = [w for w in who.replace(",", " ").replace("+", " ").replace("and", " ").split() if w.isdigit()]
            h = 1.35 * len(n) / 3 * 1.05
            c.segment((at(ppm), y), (at(ppm), y + h), color=B if "1" in n else "ink", width=3.0)
            words(c, at(ppm), y + h + 0.68, ", ".join(n), B if "1" in n else "ink")
            words(c, at(ppm), y + h + 0.27, f"{ppm:.0f}", "mutedtext")
    for p in range(0, 141, 20):
        c.segment((at(p), 1.45), (at(p), 1.33), color="ink", width=0.7)
        words(c, at(p), 1.05, str(p), "mutedtext")
    words(c, at(70), 0.45, "shift in ppm")
