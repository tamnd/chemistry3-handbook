"""P5, Chapter 3, fig:rgd-heights. The comb of carbon monoxide at 20 K and at 298 K, with the full surplus."""

from _p5_03 import CO_B, CO_D, FULL, SHAKE, TURN, Frame, base, comb, figure, page, say, says, turning_lines

H = 2.75


@figure("p5-03-heights-of-the-teeth", size=(FULL, H), kind="graph",
        alt="Two combs of carbon monoxide with the same places from 0 to 105 waves in a centimetre. At 20 kelvin only the first seven teeth are there and the third is the longest. At 298 kelvin the teeth grow up to the thirteenth and fall again. "
            "A mark shows the tooth that starts from the most crowded level: the second at 20 kelvin and the eighth at 298 kelvin.")
def draw(c):
    page(c, FULL, H)
    for k, (T, crowded, colour) in enumerate(((20, 1, TURN), (298, 7, SHAKE))):
        y = 4.35 - 3.05 * k
        f = Frame(c, (0, 105), (0, 1), (1.7, y, 12.7, y + 1.75))
        base(c, f, "place, cm⁻¹" if k else "", range(0, 101, 20))
        lines = [(j, p, s) for j, p, s in turning_lines(CO_B, float(T), CO_D) if s > 0.001 and p < 105]
        comb(c, f, [(p, s) for _, p, s in lines], colour, width=2.0)
        j, p, s = lines[crowded]
        assert j == crowded
        tip = f(p, s) + (0, 0.1)
        c.polygon([tip, tip + (-0.13, 0.24), tip + (0.13, 0.24)], fill="ink", color="ink")
        say(c, 0.1, y + 0.9, f"{T} K", size="large", color=colour)
        j, p, s = max(lines, key=lambda t: t[2])
        say(c, *(f(p, s) + (0.12, 0.12) if k == 0 else f(p, s) + (0, 0.2)), f"from $J = {j}$", pos="right" if k == 0 else "center", color=colour)
    c.polygon([(8.0, 5.55), (7.87, 5.79), (8.13, 5.79)], fill="ink", color="ink")
    say(c, 8.3, 5.66, "from the most crowded level", color="mutedtext")
    says(c, 0.1, 0.35, "calculated", pos="right")
