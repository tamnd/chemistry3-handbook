"""P5, Chapter 13, fig:sky-cloud. A piece of a cold cloud: many molecules of hydrogen and one of carbon monoxide."""

import random

from _p5_13 import COOL, FULL, GREY, MARK, WARM, figure, math, page, photon, say, says

H = 2.5


@figure("p5-13-cloud-of-hydrogen-shown-by-co", size=(FULL, H), kind="particles",
        alt="Many small pairs of white balls lie in all directions in a dark blue frame. One pair in the middle has two different balls, a dark one and a red one, and a wave goes out from it to the right, to a dish.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.3, 0.8, 10.4, 6.1, 0.3, color=COOL, width=0.8, fill="#E8EDF9")
    rng, spots = random.Random(13), [(5.3, 3.4)]
    while len(spots) < 58:
        p = (rng.uniform(0.65, 10.05), rng.uniform(1.15, 5.75))
        clear = p[0] < 5.3 or abs(p[1] - 3.4) > 0.5
        if clear and all(math.dist(p, q) > (0.62 if q != spots[0] else 1.0) for q in spots):
            spots.append(p)
    for x, y in spots[1:]:
        a = rng.uniform(0, math.pi)
        for s in (-1, 1):
            c.circle((x + 0.11 * s * math.cos(a), y + 0.11 * s * math.sin(a)), 0.13, color=GREY, width=0.6, fill="white", layer=MARK)
    c.circle((5.12, 3.3), 0.2, color="ink", width=0.7, fill="#4B5563", layer=MARK)
    c.circle((5.42, 3.48), 0.19, color="ink", width=0.7, fill="#BE123C", layer=MARK)
    photon(c, (5.8, 3.4), (11.3, 3.4), WARM, waves=9)
    c.path([(12.0 + 0.5 * math.cos(math.radians(t)) - 0.1, 3.4 + 0.8 * math.sin(math.radians(t))) for t in range(-80, 81, 5)], color="ink", width=2.0)
    c.segment((12.4, 3.4), (12.0, 3.4), width=1.0)
    c.segment((12.4, 3.4), (12.6, 2.0), width=1.2)
    say(c, 12.4, 1.6, "telescope", pos="center", size="footnotesize")
    say(c, 10.65, 4.0, "115.27 GHz", size="footnotesize", color=WARM)
    say(c, 0.35, 0.35, "white pairs: hydrogen, silent")
    say(c, 5.9, 0.35, "coloured: carbon monoxide")
    says(c, 13.2, 0.35, "drawn")
