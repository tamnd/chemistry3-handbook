"""P5, Chapter 3, fig:rgd-middle-of-mass. The point that stays at rest in hydrogen chloride and in carbon monoxide, with one scale."""

from _p5_03 import FULL, GREY, TURN, atom, figure, math, page, say, says

H = 2.0
ROWS = (("H", "Cl", 124.8, 3.6, 3.75), ("C", "O", 64.6, 48.5, 10.6))
PM = 1 / 34


@figure("p5-03-middle-of-mass", size=(FULL, H), kind="structure",
        alt="Left, hydrogen chloride: the axis of the turning goes through a point 3.6 picometres from the chlorine and 124.8 from the hydrogen. Right, carbon monoxide: the axis is 64.6 picometres from the carbon and 48.5 from the oxygen.")
def draw(c):
    page(c, FULL, H)
    y = 2.75
    for left, right, a, b, x in ROWS:
        p, q = x - a * PM, x + b * PM
        c.segment((p, y), (q, y), color=GREY, width=3)
        atom(c, p, y, left)
        atom(c, q, y, right, r=0.33 if right == "Cl" else None)
        c.segment((x, 1.75), (x, 4.1), color=TURN, width=1.1, dash="dashed", layer=9)
        ring = [(x + 0.42 * math.cos(math.radians(t)), 3.95 + 0.13 * math.sin(math.radians(t))) for t in range(-60, 241, 10)]
        c.path(ring, color=TURN, width=1.2)
        c.arrow(ring[-2], ring[-1], color=TURN, width=1.2)
        for e, words, pos in ((p, f"{a} pm", "center"), (q, f"{b} pm", "right")):
            c.segment((e, y - 0.4), (e, 1.55), color="light", width=0.8)
            if pos == "center":
                c.arrow((e, 1.75), (x, 1.75), color="ink", width=0.9, both=True)
                say(c, (e + x) / 2, 1.42, words, pos="center")
            elif b > 10:
                c.arrow((x, 1.75), (e, 1.75), color="ink", width=0.9, both=True)
                say(c, (e + x) / 2, 1.42, words, pos="center")
            else:
                say(c, e + 0.5, 1.75, words)
    say(c, 3.0, 4.6, "hydrogen chloride", pos="center", color="mutedtext")
    say(c, 10.4, 4.6, "carbon monoxide", pos="center", color="mutedtext")
    says(c, 13.2, 0.4, "calculated from the length and the masses")
