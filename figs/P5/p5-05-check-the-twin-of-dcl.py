"""P5, Chapter 5, fig:hcl-check-dcl. One tooth of DCl with its twin, at three distances of which one is right."""

from _p5_05 import FULL, LIGHT, MASS, SHARE37, Frame, base, figure, gauss_line, math, page, say, says

H = 2.4
AWAY = {"X": 2.1, "Y": 3.0, "Z": 1.1}


@figure("p5-05-check-the-twin-of-dcl", size=(FULL, H), kind="spectrum",
        alt="Three panels, X, Y and Z, each with a tall peak at zero and a smaller peak of about a third of the height to the left of it. The distance is 2.1 waves in a centimetre in X, 3.0 in Y and 1.1 in Z.")
def draw(c):
    page(c, FULL, H)
    d = MASS["D"] if "D" in MASS else 2.014101778
    light, heavy = (d * MASS[a] / (d + MASS[a]) for a in ("Cl35", "Cl37"))
    right = 2090.80 * (1 - math.sqrt(light / heavy))
    assert abs(right - AWAY["Y"]) < 0.15 and LIGHT
    for k, (letter, away) in enumerate(AWAY.items()):
        f = Frame(c, (-4, 1.4), (0, 1.12), (0.5 + 4.35 * k, 1.3, 4.1 + 4.35 * k, 5.2))
        gauss_line(c, f, [(0, 1.0), (-away, SHARE37)], 0.45)
        base(c, f, "", range(-4, 2), over=0.15)
        say(c, *(f(-3.9, 1.05)), letter)
    say(c, 13.1, 0.72, "distance from the large tooth, cm⁻¹", pos="left", color="mutedtext")
    says(c, 0.4, 0.3, "drawn", pos="right")
