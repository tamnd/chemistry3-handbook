"""P5, Chapter 5, fig:hcl-check-bend. Four bands around their middles, for a check."""

from _p5_05 import FULL, Frame, band, base, dioxide, figure, page, say, says, straight, teeth

H = 3.55


@figure("p5-05-check-bend-or-stretch", size=(FULL, H), kind="spectrum",
        alt="Four rows with the letters A to D on one axis from 50 below the middle to 50 above it. A: close teeth 1.6 apart and a needle in the middle. B: teeth 3.8 apart and an empty middle. C: teeth 1.6 apart and an empty middle that is a little wider than one gap. D: teeth 2.4 apart and a needle in the middle. The needles are cut off.")
def draw(c):
    page(c, FULL, H)
    co = [(a, j, p - 2143.27, s) for a, j, p, s in band(2143.27, 1.92253, 1.90502, 298)]
    moved = [(a, j, p - 2349.14, s) for a, j, p, s in dioxide("stretch", 298, 2349.14, 0.38714)]
    rows = (("A", [(a, j, p - 668, s) for a, j, p, s in dioxide("bend", 298, 668.0)]), ("B", co), ("C", moved),
            ("D", [(a, j, p - 800, s) for a, j, p, s in straight("bend", 298, 800.0, 1.2, 1.2, 1)]))
    for k, (letter, lines) in enumerate(rows):
        y0 = 7.15 - 1.95 * k
        f = Frame(c, (-50, 50), (0, 1), (1.0, y0, 12.7, y0 + 1.45))
        most = max(s for a, _, _, s in lines if a != "Q")
        needle = [x for x in lines if x[0] == "Q"]
        teeth(c, [(a, j, p, s / most) for a, j, p, s in lines if a != "Q" and abs(p) < 50], f, "ink", 1.0)
        if needle:
            c.segment(f(0, 0), f(0, 1.08), width=2.6)
        base(c, f, "", range(-40, 41, 20), numbers=k == 3)
        say(c, 0.4, y0 + 0.7, letter)
    say(c, 13.0, 0.45, "distance from the middle, cm⁻¹", pos="left", color="mutedtext")
    says(c, 0.4, 0.45, "calculated, the needles cut off", pos="right")
