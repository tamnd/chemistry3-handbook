"""O1, Chapter 13, fig:oxy-strain. The account of the strain from heats of formation, and two drawn hills for the opening with a base."""

from _o1_13 import FORMATION, IN, OUT, arrow, lines, np, page, tint, words

from chb.figlib import FULL, figure

H = 3.0
START, RING, CHAIN = -252.2, -52.6, -84.0            # kJ/mol, gases: ethoxyethane, oxirane, ethane
STRAIN = RING + CHAIN - START
assert round(STRAIN, 1) == 115.6 and FORMATION


@figure("o1-13-strain-with-oxygen", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Left: two levels on a scale from minus 260 to minus 120 kilojoules per mole. Ethoxyethane is at minus 252, and oxirane with ethane is at minus 137. The difference is 116. "
            "Right: two drawn curves for the opening with a base. The ring starts higher, has a lower hill and ends far lower. The open ether starts lower and has a high hill.")
def strain(c):
    page(c, FULL, H)
    Y = lambda e: 1.0 + (e + 260) * 5.2 / 150
    c.segment((1.45, 1.0), (1.45, 6.5), color="ink", width=0.9)
    for e in range(-250, -109, 50):
        c.segment((1.45, Y(e)), (1.35, Y(e)), color="ink", width=0.8)
        words(c, 1.25, Y(e), f"${e}$", pos="left")
    words(c, 0.2, 7.05, "heat of formation in kJ/mol", pos="right")
    top, low = Y(RING + CHAIN), Y(START)
    c.segment((1.8, low), (3.6, low), color=IN, width=2.4)
    c.segment((3.9, top), (5.9, top), color=OUT, width=2.4)
    words(c, 2.7, low + 0.35, "ethoxyethane", IN)
    words(c, 4.9, top + 0.35, "oxirane + ethane", OUT)
    c.segment((3.6, low), (5.6, low), color="muted", width=0.7, dash="dashed")
    c.path([(4.9, low + 0.06), (4.9, top - 0.08)], color="ink", width=1.0, arrow="<->")
    lines(c, 5.0, (low + top) / 2, ["116 kJ/mol", "of strain"], pos="right")
    c.segment((7.0, 0.3), (7.0, 7.2), color="light", width=0.8)
    # the two hills, drawn
    t = np.linspace(0, 1, 90)
    smooth = lambda s: s * s * (3 - 2 * s)

    def hill(a, m, b, p=0.45):
        return [(7.9 + 4.7 * s, a + (m - a) * smooth(s / p) if s < p else m + (b - m) * smooth((s - p) / (1 - p))) for s in t]
    ring, chain = hill(3.6, 4.95, 1.6), hill(1.95, 6.1, 1.6)
    c.path([(7.5, 0.95), (7.5, 6.9)], color="ink", width=0.9, arrow="->")
    c.path([(7.5, 0.95), (13.1, 0.95)], color="ink", width=0.9, arrow="->")
    c.polyline(chain, color=IN, width=1.6)
    c.polyline(ring, color=OUT, width=1.6)
    words(c, 7.65, 7.05, "energy", pos="right")
    words(c, 10.3, 0.5, "the ring or the chain opens")
    words(c, 11.0, 5.95, "open ether", IN, "right")
    words(c, 8.75, 4.95, "ring", OUT, "left")
    assert arrow and tint
