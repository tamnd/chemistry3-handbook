"""P5, Chapter 4, fig:shk-stiffness-and-mass. The place of the strong line against the stiffness for three pairs of masses.
The moving figure is interactive/stiffness-and-mass."""

from _p5_04 import (
    FULL,
    JUMP,
    MARK,
    SHAKE,
    SPRING,
    TURN,
    Frame,
    across,
    figure,
    math,
    page,
    say,
    says,
    upright,
)

H = 3.0
PAIRS = (("H and Cl", "HCl", 0.97959, 2885.98, TURN, "solid"), ("C and O", "CO", 6.85621, 2143.27, SHAKE, "dashed"), ("I and I", "I₂", 63.4522, 213.3, JUMP, "dotted"))


@figure("p5-04-stiffness-and-mass", size=(FULL, H), kind="graph",
        alt="Three curves of the wavenumber of the line against the stiffness of the spring, from 0 to 2400 newtons per metre. All three bend like a root. The curve for hydrogen and chlorine lies highest, the one for carbon and oxygen far below it, the one for two iodine atoms near the bottom. Points mark hydrogen chloride at 481 and 2886, carbon monoxide at 1856 and 2143, iodine at 170 and 213.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 2400), (0, 6600), (1.6, 1.2, 11.3, 6.6))
    across(c, f, (0, 500, 1000, 1500, 2000), "stiffness, N/m")
    upright(c, f, (0, 2000, 4000, 6000), "place of the line, cm⁻¹", grid=True, form="{:g}")
    for words, name, mass, place, colour, dash in PAIRS:
        f.curve(lambda k, m=mass: SPRING * math.sqrt(k / m), 0, 2400, color=colour, width=1.6, dash=dash, n=400)
        k = mass * (place / SPRING) ** 2
        assert round(k) in (481, 1856, 170), k
        c.circle(f(k, place), 0.1, color=colour, width=0.5, fill=colour, layer=MARK)
        say(c, *(f(k, place) + (0.15, -0.3) if name != "I₂" else f(330, 640)), f"{name}: {place:.0f}", color=colour)
        say(c, *(f(2400, SPRING * math.sqrt(2400 / mass)) + (0.15, 0)), words, size="normalsize", color=colour)
    says(c, 6.4, 0.25, "calculated")
