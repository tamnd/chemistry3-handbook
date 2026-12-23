"""P3, Chapter 3, fig:tab-closed-free. Naphthalene burns in steel and under a free lid. The start and the end have one temperature."""

from _p3_03 import GREY, HEAT, RT, STEEL, WATER, WORK, grey, page, rect, tint, words

from chb.figlib import FULL, figure, particles

W0, HIGH = 2.3, 3.3                                      # the inside of each vessel, in cm


def gas(c, x, y, h, after):
    """The gas of one mole of naphthalene: 12 molecules of oxygen, or 10 of carbon dioxide and a layer of water."""
    v = particles.Vessel((x + 0.1, y + (0.45 if after else 0.35), x + W0 - 0.1, y + h - 0.08))
    if after:
        rect(c, x, y, x + W0, y + 0.3, WATER, None)
        particles.fill(c, v, {"CO2": 10}, r=0.13, seed=6)
    else:
        rect(c, x + 0.9, y, x + 1.4, y + 0.22, "white")
        particles.fill(c, v, {"O2": 12}, r=0.13, seed=3)


@figure("p3-03-closed-and-free", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two pairs of vessels. In the steel pair twelve molecules of oxygen and a grain become ten of carbon dioxide and some water, and the walls stay. "
            "In the other pair the free lid is lower at the end. Red arrows show heat that leaves; it is 5.0 kJ larger under the lid.")
def two(c):
    page(c, FULL, 2.95)
    assert round(2 * RT, 1) == 5.0
    y = 1.75
    for x, after in ((0.45, False), (3.75, True)):
        rect(c, x - 0.25, y - 0.25, x + W0 + 0.25, y + HIGH + 0.25, STEEL, "ink", 1.0)
        rect(c, x, y, x + W0, y + HIGH, "white", "ink", 0.7)
        gas(c, x, y, HIGH, after)
    for x, after in ((7.35, False), (10.65, True)):
        h = HIGH * (10 / 12 if after else 1)
        if after:
            c.segment((x, y + HIGH), (x + W0, y + HIGH), color=GREY, width=0.8, dash="dashed")
            c.arrow((x + 0.35, y + HIGH + 0.62), (x + 0.35, y + h + 0.27), color=WORK, width=1.8)
        gas(c, x, y, h, after)
        c.path([(x, y + 4.0), (x, y), (x + W0, y), (x + W0, y + 4.0)], color="ink", width=1.4)
        rect(c, x + 0.03, y + h, x + W0 - 0.03, y + h + 0.24, tint(GREY, 0.45), "ink", 0.8)
    for x in (3.1, 10.0):
        c.arrow((x + 0.03, y + 1.5), (x + 0.42, y + 1.5), color="ink", width=1.2)
    for x, half in ((4.9, 0.13), (11.8, 0.17)):
        c.polygon([(x - half, 1.42), (x - half, 0.95), (x - half - 0.14, 0.95), (x, 0.6), (x + half + 0.14, 0.95), (x + half, 0.95), (x + half, 1.42)],
                  fill=HEAT, color=None)
    words(c, 3.25, 7.05, "steel: nothing moves")
    words(c, 10.15, 7.05, "a free lid: the air pushes it down")
    words(c, 4.9, 0.28, r"heat $-\Delta U$", HEAT)
    words(c, 10.6, 0.28, r"heat $-\Delta H$, larger by $5.0$ kJ/mol", HEAT)
    for x, t in ((1.6, "before"), (8.5, "before")):
        grey(c, x, 1.15 if x < 5 else 1.4, t)
