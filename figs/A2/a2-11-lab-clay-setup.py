"""A2, Chapter 11, fig:noe-lab-setup. The flat model of carvacrol from balls and toothpicks, with a ruler of paper. The unit is one stick."""

from _a2_11 import FULL, figure, math, np, page, tint, words

CARBON_BALL, OXYGEN_BALL, UNIT, AT = "#6B7280", "#BE123C", 1.38, (3.3, 4.45)


def way(angle, r=1.0):
    return r * np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])


def model():
    """The balls as (kind, place) and the sticks as pairs of them, in sticks. Corner 1 is on top, and the numbers go with the clock."""
    ball, stick = {}, []
    for k in range(1, 7):
        ball[k] = ("C", way(150 - 60 * k))
        stick.append((k, k % 6 + 1))
    for name, kind, k in (("O", "O", 1), ("CH3", "C", 2), ("CH", "C", 5), ("H3", "H", 3), ("H4", "H", 4), ("H6", "H", 6)):
        ball[name] = (kind, way(150 - 60 * k, 2.0))
        stick.append((k, name))
    for name, k, lean in (("O", 1, 60), ("CH3", 2, -60), ("CH", 5, 60)):
        ball["h" + name] = ("h", ball[name][1] + way(150 - 60 * k + lean))
        stick.append((name, "h" + name))
    return ball, stick


@figure("a2-11-lab-clay-setup", size=(FULL, 3.25), aspect="auto", kind="apparatus",
        alt="A flat model from above: six grey balls in a ring with the numbers 1 to 6, a red ball on corner 1, two more grey balls on corners 2 and 5, "
            "white balls on 3, 4 and 6, and three coloured small balls that lean to the white ones. A strip of paper with marks lies along "
            "the balls on 3 and 4 and says two sticks. Beside the model: 8 carbon, 1 oxygen, 3 white and 3 coloured hydrogen balls, 15 sticks.")
def lab(c):
    page(c, FULL, 3.25)
    ball, stick = model()
    far = lambda a, b: np.linalg.norm(ball[a][1] - ball[b][1])
    assert (len(ball), len(stick)) == (15, 15)
    assert max(abs(far(*p) - 3 ** 0.5) for p in (("hO", "H6"), ("hCH3", "H3"), ("hCH", "H4"))) < 1e-9 and abs(far("H3", "H4") - 2) < 1e-9
    at = {k: np.array(AT) + UNIT * p for k, (_, p) in ball.items()}
    for a, b in stick:
        c.segment(at[a], at[b], color="#B08A5A", width=2.2)
    size = {"C": 0.3, "O": 0.3, "H": 0.21, "h": 0.21}
    fill = {"C": tint(CARBON_BALL, 0.35), "O": tint(OXYGEN_BALL, 0.35), "H": "white", "h": "#EAB308"}
    for k, (kind, _) in ball.items():
        c.circle(at[k], size[kind], n=40, color="ink", fill=fill[kind], width=0.9)
        if isinstance(k, int):
            words(c, *(np.array(AT) + 0.58 * (at[k] - AT)), str(k))
    e = (at["H4"] - at["H3"]) / np.linalg.norm(at["H4"] - at["H3"])
    n = np.array([-e[1], e[0]])
    n = n if n[1] < 0 else -n
    place = lambda s, t: tuple(at["H3"] + UNIT * s * e + (0.27 + t) * n)
    c.polygon([place(-0.35, 0), place(2.6, 0), place(2.6, 0.5), place(-0.35, 0.5)], color="ink", fill="white", width=0.8)
    for s in np.arange(0, 2.51, 0.5):
        c.segment(place(s, 0), place(s, 0.24 if s % 1 == 0 else 0.13), color="ink", width=1.0)
    q = place(1.0, 0.95)
    words(c, q[0] + 0.75, q[1] - 0.05, "2 sticks")
    for y, kind, text in ((6.3, "C", "8 balls for carbon"), (5.5, "O", "1 ball for oxygen"), (4.7, "H", "3 white balls, H on the ring"),
                          (3.9, "h", r"3 coloured balls: OH, CH and CH$_3$")):
        c.circle((7.9, y), size[kind], n=40, color="ink", fill=fill[kind], width=0.9)
        c.text((8.4, y), r"\strut " + text, pos="right", gap=0)
    c.segment((7.55, 3.1), (8.25, 3.1), color="#B08A5A", width=2.2)
    c.text((8.4, 3.1), r"\strut 15 toothpicks of one length", pos="right", gap=0)
    c.polygon([(7.55, 2.15), (8.25, 2.15), (8.25, 2.45), (7.55, 2.45)], color="ink", fill="white", width=0.8)
    c.text((8.4, 2.3), r"\strut a ruler of paper, in sticks", pos="right", gap=0)
