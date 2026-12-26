"""P5, Chapter 13, fig:sky-lab-sheet. The sheet of the lab: ten strips of air and the ground."""

from _p5_13 import BACK, COOL, FULL, WARM, day, figure, page, say, says, tint

H = 2.9


def middle(k):
    """The temperature in the middle of the k-th tenth of the air, counted from the ground: pressure (0.95 - 0.1 k) of the ground."""
    want, lo, hi = 1013.25 * (0.95 - 0.1 * k), 0.0, 45.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if day(m)[1] > want else (lo, m)
    return day(lo)[0]


@figure("p5-13-lab-layers-of-paper", size=(FULL, H), kind="drawing",
        alt="A sheet with ten strips one above the other and three empty columns for marks. From the ground up the strips have 285, 279, 273, 265, 257, 248, 236, 221, 217 and 217 kelvin. Below them is the ground with 288 kelvin. An arrow at the left goes from space down.")
def draw(c):
    page(c, FULL, H)
    T = [round(middle(k)) for k in range(10)]
    assert T == [285, 279, 273, 265, 257, 248, 236, 221, 217, 217], T
    top = 6.35
    for k in range(11):
        y = 1.0 + 0.48 * k
        name = "ground" if k == 0 else f"strip {k}"
        c.polygon([(1.6, y), (12.9, y), (12.9, y + 0.48), (1.6, y + 0.48)], color="muted", width=0.6, fill=tint(WARM, 0.75) if k == 0 else tint(COOL, 0.62 + 0.033 * k), layer=BACK)
        say(c, 1.75, y + 0.24, name, size="footnotesize")
        say(c, 4.6, y + 0.24, "288 K" if k == 0 else f"{T[k - 1]} K", pos="left", size="footnotesize")
    for x in (4.9, 7.55, 10.2):
        c.segment((x, 1.0), (x, 1.0 + 0.48 * 11), color="muted", width=0.8)
    for x, w in ((6.2, "caught badly"), (8.9, "caught well"), (11.5, "twice the gas")):
        say(c, x, top + 0.3, w, pos="center", size="footnotesize")
    c.arrow((0.9, top), (0.9, 1.2), width=1.2)
    say(c, 0.9, top + 0.3, "space", pos="center", size="footnotesize")
    say(c, 0.2, 0.45, "begin at the top, one throw for each strip", size="footnotesize", color="mutedtext")
    says(c, 13.2, 0.45, "calculated temperatures, drawn sheet")
