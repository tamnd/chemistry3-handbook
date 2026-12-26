"""P5, Chapter 5, fig:hcl-heavier-ladder. One valley, and the levels of shaking of the light and of the heavy molecule."""

from _p5_05 import FULL, HEAVY, LIGHT, MR, PAIRS, SHAKE, STATE0, figure, math, page, say, says

H = 3.1
TIMES = 60


@figure("p5-05-heavier-chlorine-lower-ladder", size=(FULL, H), kind="energy-profile",
        alt="One valley. In its left half stand three levels of the molecule with chlorine 35, drawn solid, in its right half three levels of the molecule with chlorine 37, drawn dashed and a little lower. The higher the level, the larger the distance. The steps from v = 0 to v = 1 are 2885.98 and 2883.87.")
def draw(c):
    page(c, FULL, H)
    one, ratio = PAIRS["HCl"], math.sqrt(MR[0] / MR[1])
    high = 5.6 / one.shaking(2)
    path = [(0.01 * k, 0.62 * (0.01 * k) ** 2 * (1 - 0.055 * 0.01 * k)) for k in range(-300, 366)]
    c.path([(6.65 + x, 0.75 + h) for x, h in path], width=1.6)
    lower = []
    for v in range(3):
        light = one.shaking(v)
        heavy = one.we * ratio * (v + 0.5) - one.wexe * ratio ** 2 * (v + 0.5) ** 2
        lower.append(light - heavy)
        y, z = 0.75 + high * light, 0.75 + high * (light - TIMES * (light - heavy))
        r = max(-x for x, h in path if h <= y - 0.75)
        s = max(x for x, h in path if h <= z - 0.75)
        c.segment((6.65 - r, y), (6.5, y), color=STATE0, width=1.8)
        c.segment((6.8, z), (6.65 + s, z), color=SHAKE, width=1.8, dash="dashed")
        say(c, 6.5 - r, y, f"$v = {v}$", pos="left", color=STATE0)
        say(c, 6.8 + s, z, f"$v = {v}$", color=SHAKE)
    assert lower[0] < lower[1] < lower[2]
    say(c, 0.4, 5.3, "H³⁵Cl", color=STATE0)
    say(c, 0.4, 4.85, "first step", color=STATE0)
    say(c, 0.4, 4.4, f"{LIGHT[0]:.2f} cm⁻¹", color=STATE0)
    say(c, 13.0, 4.5, "H³⁷Cl", pos="left", color=SHAKE)
    say(c, 13.0, 4.05, "first step", pos="left", color=SHAKE)
    say(c, 13.0, 3.6, f"{HEAVY[0]:.2f} cm⁻¹", pos="left", color=SHAKE)
    says(c, 13.3, 0.3, "calculated")
