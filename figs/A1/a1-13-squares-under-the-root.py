"""A1, Chapter 13, fig:ubg-squares. The four sources as squares, and the square of the total with the same area."""

from _a1_13 import REPEATS, SOURCES, STRUT, TOTAL, W, page, square
from chb.figlib import FULL, figure

H, K = 2.2, 4.05
ORDER = sorted(SOURCES, key=lambda s: -s[1])
SHARE = {n: u * u / TOTAL**2 * 100 for n, u, _ in SOURCES}
assert [f"{SHARE[n]:.1f}" for n, _, _ in ORDER] == ["58.1", "25.8", "14.5", "1.6"]
WORDS = {"end point": "58 %", "repeats": "26 %", "iodine": "14.5 %", "glass": "1.6 %"}


@figure("a1-13-squares-under-the-root", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four squares in a row: end point with side 0.60 and a share of 58 percent, repeats 0.40 and 26 percent, iodine 0.30 and 14.5 percent, glass 0.10 and 1.6 percent. After an equals sign one larger square with side 0.79, the total.")
def squares(c):
    page(c, FULL, H)
    x, y = 0.45, 1.3
    for k, (name, u, colour) in enumerate(ORDER):
        words = WORDS[name].replace("%", r"\%")
        square(c, x, y, K * u, colour, "" if u < 0.2 else words, (name, f"{u:.2f}"))
        if u < 0.2:
            c.text((x + K * u / 2, y + K * u + 0.3), STRUT + words)
        x += K * u
        c.text((x + 0.3, y + 0.4), "$+$" if k < 3 else "$=$")
        x += 0.62
    square(c, x + 0.1, y, K * TOTAL, REPEATS, "", ("the total", "0.79"), k=0.9)
    assert x + 0.1 + K * TOTAL < W
    c.text((x + 0.1 + K * TOTAL / 2, y + K * TOTAL / 2), STRUT + "the same area", color="mutedtext")
