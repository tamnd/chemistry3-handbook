"""E4, Chapter 6: three crystals with one formula. The lines come from data/E4/mineral-energies, the neighbours of aluminium from Zhu 2012."""

from _e4_gba import (
    AND,
    FILL,
    FULL,
    GREY,
    INK,
    KY,
    MARK,
    QUARTZ,
    SIL,
    TRIPLE,
    Fields,
    ball,
    bold,
    card,
    figure,
    lines,
    math,
    page,
    rect,
    ring,
    tint,
    way,
    words,
)


@figure("e4-06-three-fields", size=(FULL, 3.0), aspect="auto", kind="phase-map",
        alt="A map of temperature from 400 to 800 °C and pressure from 0 to 1 GPa. Kyanite lies at the top left, at high pressure. Andalusite lies at the bottom left, sillimanite on the right. The three lines meet at 532 °C and 0.41 GPa.")
def three_fields(c):
    """E4, Chapter 6, fig:gba-three-fields."""
    page(c, FULL, 3.0)
    m = Fields(c, (1.5, 1.25, 9.2, 6.9))
    m.names(si=(700, 0.55))
    m.sheet()
    ring(c, m.at(*TRIPLE), r=0.11)
    way(c, (9.6, 3.05), (m.at(*TRIPLE)[0] + 0.2, m.at(*TRIPLE)[1] - 0.04), color=GREY, width=1.0)
    lines(c, 9.7, 3.25, ["all three together:", "532 °C, 0.41 GPa"], step=0.5)
    lines(c, 9.7, 6.6, ["Three crystals,", "one formula:", "Al$_2$SiO$_5$"], step=0.5)
    lines(c, 9.7, 1.9, ["Lines from tables,", "a model"], step=0.5, color=GREY)


@figure("e4-06-three-structures", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Three cards, one for each crystal. In all three one half of the aluminium has six oxygen ions round it. The other half has six in kyanite, five in andalusite and four in sillimanite. A mole takes 44.15, 51.52 and 49.86 cubic centimetres.")
def three_structures(c):
    """E4, Chapter 6, fig:gba-three-structures."""
    page(c, FULL, 2.55)
    kinds = (("kyanite", KY, 6, "44.15 cm³"), ("andalusite", AND, 5, "51.52 cm³"), ("sillimanite", SIL, 4, "49.86 cm³"))
    for i, (name, color, n, vol) in enumerate(kinds):
        x = 0.1 + 4.46 * i
        card(c, x, 0.1, x + 4.3, 6.35)
        bold(c, x + 2.15, 5.95, name, color=color)
        for u, k, title in ((x + 1.1, 6, "one half"), (x + 3.15, n, "other half")):
            for j in range(k):
                a = math.pi / 2 + 2 * math.pi * j / k
                p = (u + 0.68 * math.cos(a), 3.75 + 0.68 * math.sin(a))
                c.segment((u + 0.3 * math.cos(a), 3.75 + 0.3 * math.sin(a)), (u + 0.46 * math.cos(a), 3.75 + 0.46 * math.sin(a)), color=INK, width=1.1)
                ball(c, *p, 0.21, "#B4442B", k=0.55)
            ball(c, u, 3.75, 0.29, color, "Al", k=0.6, size="footnotesize")
            words(c, u, 5.2, title, color=GREY)
            words(c, u, 2.45, f"{k} O", color=INK)
        words(c, x + 2.15, 1.35, vol)
        words(c, x + 2.15, 0.7, "for one mole", color=GREY)


@figure("e4-06-check-which-field", size=(FULL, 2.8), aspect="auto", kind="phase-map",
        alt="The map of the three crystals with four open rings. A lies at 460 °C and 0.7 GPa, B on the line between kyanite and sillimanite at 650 °C, C at 480 °C and 0.15 GPa, D at 720 °C and 0.35 GPa.")
def check_which_field(c):
    """E4, Chapter 6, fig:gba-check-which-field."""
    page(c, FULL, 2.8)
    m = Fields(c, (1.5, 1.25, 9.2, 6.4))
    m.sheet()
    for name, x, y in (("A", 460, 0.7), ("B", 650, 0.658), ("C", 480, 0.15), ("D", 720, 0.35)):
        m.ring(x, y, name=name)
    lines(c, 9.7, 5.9, ["Four rocks,", "invented."], step=0.5)
    lines(c, 9.7, 4.5, ["The names of the", "three fields are", "missing."], step=0.5, color=GREY)


@figure("e4-06-problem-three-rocks", size=(FULL, 2.8), aspect="auto", kind="phase-map",
        alt="The map of the three crystals with three open rings. P lies at 500 °C and 0.2 GPa, Q at 650 °C and 0.4 GPa, R at 550 °C and 0.6 GPa.")
def problem_three_rocks(c):
    """E4, Chapter 6, fig:gba-problem-three-rocks."""
    page(c, FULL, 2.8)
    m = Fields(c, (1.5, 1.25, 9.2, 6.4))
    m.sheet()
    for name, x, y in (("P", 500, 0.2), ("Q", 650, 0.4), ("R", 550, 0.6)):
        m.ring(x, y, name=name)
    lines(c, 9.7, 5.9, ["Three rocks,", "invented"], step=0.5)


@figure("e4-06-problem-andalusite-turns", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three pictures of one rock under a lens. First a large crystal of andalusite. Then the same outline with a rim of thin needles of sillimanite. Last the outline is full of needles, and no andalusite is left.")
def andalusite_turns(c):
    """E4, Chapter 6, fig:gba-problem-andalusite-turns."""
    page(c, FULL, 2.3)
    for i, title in enumerate(("early", "later", "last")):
        x = 0.1 + 4.46 * i
        card(c, x, 0.1, x + 4.3, 5.7, fill=tint(QUARTZ, 0.75))
        bold(c, x + 2.15, 5.25, title)
        rect(c, x + 0.95, 1.5, x + 3.35, 4.6, color=AND, fill=tint(AND, 0.45) if i < 2 else tint(SIL, 0.8), layer=FILL)
        for k in range(48 if i else 0):
            u, v = x + 1.18 + 0.39 * (k % 6) + 0.05 * (k % 3), 1.72 + 0.38 * (k // 6) + 0.05 * (k % 2)
            if i == 1 and 0 < k % 6 < 5 and 0 < k // 6 < 7:
                continue
            a = 2.4 * k
            c.segment((u - 0.17 * math.cos(a), v - 0.17 * math.sin(a)), (u + 0.17 * math.cos(a), v + 0.17 * math.sin(a)), color=SIL, width=1.5, layer=MARK)
        words(c, x + 2.15, 0.85, ("andalusite", "needles on the rim", "only sillimanite")[i], color=(AND, INK, SIL)[i])
