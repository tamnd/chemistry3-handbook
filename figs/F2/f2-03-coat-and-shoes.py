"""F2, Chapter 3, fig:eha-coat-and-shoes. A person who is ready for the laboratory, from head to foot."""

from _f2_03 import GLASS, GOOD, SKIN, STEEL, limbs, open_hand, spline

from chb.figlib import WIDE, figure, tint

HAIR = "#5B4636"


@figure("f2-03-coat-and-shoes", size=(WIDE, 3.6), kind="drawing",
        alt="A person from the front with goggles, a closed white coat with long sleeves, gloves, long trousers and closed shoes. Long hair is tied back. Lines lead from each "
            "part to its reason: hair tied back, away from flames; goggles, against splashes; long sleeves and closed buttons; trousers down to the shoe; closed "
            "shoes, not of cloth.")
def ready(c):
    c.view(0, 10.7, 0, 9.4)
    x = 5.0
    # hair behind the neck, then trousers and shoes
    c.circle((x, 9.12), 0.24, fill=tint(HAIR, 0.3), color=HAIR, width=0.8)
    c.polygon(spline([(x - 0.6, 8.35), (x - 0.4, 8.9), (x, 9.04), (x + 0.4, 8.9), (x + 0.6, 8.35), (x + 0.4, 8.0), (x - 0.4, 8.0)], 6, closed=True), fill=tint(HAIR, 0.3), color=HAIR, width=0.8)
    limbs(c, [((x - 0.42, 3.4), (x - 0.5, 0.75), 0.4, 0.3), ((x + 0.42, 3.4), (x + 0.5, 0.75), 0.4, 0.3)], (0, 0), fill=tint(STEEL, 0.45), edge=STEEL)
    for s in (-1, 1):
        c.polygon(spline([(x + s * 0.2, 0.25), (x + s * 0.2, 0.62), (x + s * 0.5, 0.78), (x + s * 0.85, 0.62), (x + s * 1.2, 0.42), (x + s * 1.22, 0.25)], 5) + [(x + s * 0.2, 0.25)],
                  fill=tint(HAIR, 0.25), color=HAIR, width=0.9)
    # hands, then sleeves
    for s in (-1, 1):
        open_hand(c, (x + s * 1.72, 4.0), size=0.72, angle=180 + s * 8, flip=s > 0, arm=0.2)
        limbs(c, [((x + s * 0.95, 6.6), (x + s * 1.45, 5.4), 0.36, 0.31), ((x + s * 1.45, 5.4), (x + s * 1.68, 4.25), 0.31, 0.27)], (0, 0), fill="white", edge="ink", w=0.03)
    # neck, coat
    limbs(c, [((x, 7.6), (x, 7.0), 0.24, 0.28)], (0, 0), fill=tint(SKIN, 0.75), edge="ink")
    c.polygon([(x - 0.35, 7.15), (x - 1.15, 6.85), (x - 1.05, 5.2), (x - 1.25, 2.6), (x + 1.25, 2.6), (x + 1.05, 5.2), (x + 1.15, 6.85), (x + 0.35, 7.15), (x, 6.55)], fill="white", width=1.1)
    c.segment((x, 6.55), (x, 2.6), width=0.9)
    for i in range(5):
        c.circle((x + 0.14, 6.2 - 0.72 * i), 0.06, fill=STEEL, color=None)
    for s in (-1, 1):
        c.path([(x + s * 0.35, 7.15), (x + s * 0.55, 6.55), (x, 6.15)], width=0.8)
        c.path([(x + s * 0.4, 4.3), (x + s * 0.95, 4.3), (x + s * 0.95, 3.55), (x + s * 0.4, 3.55), (x + s * 0.4, 4.3)], width=0.6, color="muted")
    # face and goggles
    c.polygon(spline([(x - 0.52, 8.35), (x - 0.38, 8.8), (x, 8.92), (x + 0.38, 8.8), (x + 0.52, 8.35), (x + 0.36, 7.75), (x, 7.52), (x - 0.36, 7.75)], 6, closed=True), fill=tint(SKIN, 0.75), width=0.9)
    c.polygon(spline([(x - 0.54, 8.3), (x - 0.45, 8.52), (x, 8.55), (x + 0.45, 8.52), (x + 0.54, 8.3), (x + 0.36, 8.08), (x, 8.18), (x - 0.36, 8.08)], 6, closed=True), fill=tint(GLASS, 0.8), color=GOOD, width=1.6)
    for s in (-1, 1):
        c.circle((x + s * 0.23, 8.32), 0.05, fill="ink", color=None)
    c.path(spline([(x - 0.15, 7.8), (x, 7.75), (x + 0.15, 7.8)], 4), width=0.8)
    for p, q, pos, a, b in (((x + 0.26, 9.12), (7.4, 8.9), "right", "hair tied back,", "away from flames"), ((x - 0.52, 8.3), (3.0, 8.3), "left", "goggles, against", "splashes"),
                            ((x + 1.65, 5.9), (7.4, 6.4), "right", "long sleeves,", "buttons closed"), ((x - 2.1, 3.7), (2.5, 4.4), "left", "gloves only for", "some jobs"),
                            ((x + 0.85, 1.7), (7.4, 2.2), "right", "trousers down", "to the shoe"), ((x - 1.2, 0.45), (2.9, 0.75), "left", "closed shoes,", "not of cloth")):
        c.path([p, q], color="muted", width=0.6)
        c.text((q[0], q[1] + 0.22), a, pos=pos, gap=3)
        c.text((q[0], q[1] - 0.25), b, pos=pos, gap=3)
