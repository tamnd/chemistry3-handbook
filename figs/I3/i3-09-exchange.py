"""I3, Chapter 9, Section 5: a carbon group changes its metal, and the quiet end of the scale. fig:slk-moves, fig:slk-downhill, fig:slk-quiet,
fig:slk-warning."""


from _i3 import CARBON, CHLORINE, EDGE, GIFT, METAL, OTHER, RIGHT, SHORE, SOFT, bold, ce, page, panel, say
from _i3_09 import EN, ball, words
from chb.figlib import FULL, figure, tint

STICK = "#7B8797"


@figure("i3-09-carbon-group-moves", size=(FULL, 2.05), aspect="auto", kind="mechanism",
        alt="Three steps. R on magnesium and chloride on zinc. Then a square in which R and chlorine are bridges between the two metals. Then R on zinc and chloride "
            "on magnesium.")
def moves(c):
    page(c, FULL, 2.05)
    y = 2.85

    def two(x, first, second):
        """Magnesium above with one group, zinc below with the other."""
        for metal, h, kind in (("Mg", y + 0.75, first), ("Zn", y - 0.75, second)):
            c.segment((x - 0.7, h), (x + 0.75, h), color=STICK, width=2.4)
            ball(c, x - 0.7, h, metal, 0.33)
            ball(c, x + 0.75, h, kind, 0.27)

    two(1.7, "R", "Cl")
    two(11.8, "Cl", "R")
    x = 6.75
    for a in ((x - 0.95, y), (x + 0.95, y)):
        for b, s in (((x, y + 0.95), "R"), ((x, y - 0.95), "Cl")):
            c.segment(a, b, color=STICK, width=2.0, dash="dashed")
    for p, k, r in (((x - 0.95, y), "Mg", 0.33), ((x + 0.95, y), "Zn", 0.33), ((x, y + 0.95), "R", 0.27), ((x, y - 0.95), "Cl", 0.27)):
        ball(c, *p, k, r)
    for a in ((3.3, 4.9), (8.6, 10.2)):
        c.arrow((a[0], y), (a[1], y), color="ink", width=1.4)
    for h, t in ((1.7, "before"), (x, "in the middle, a sketch"), (11.8, "after")):
        say(c, h, 0.75, t)


def gain(a, b):
    return 96.5 * (EN[a] - EN[b]) ** 2


@figure("i3-09-downhill-by-partners", size=(FULL, 2.8), aspect="auto", kind="energy-profile",
        alt="Bars of the gain from polarity. Magnesium with carbon 148 and zinc with chlorine 220 together make 368. Magnesium with chlorine 330 and zinc with carbon 78 "
            "make 408 kilojoules per mole. The second couple lies 40 lower.")
def downhill(c):
    page(c, FULL, 2.8)
    k, top = 0.0118, 6.0
    c.segment((1.6, top), (12.9, top), color="ink", width=1.0)
    say(c, 0.2, 6.6, "gain from polarity, kJ/mol, computed", pos="right")
    say(c, 1.45, top, "0", pos="left", size="small")
    for h in (100, 200, 300, 400):
        c.segment((1.6, top - k * h), (12.9, top - k * h), color="light", width=0.8)
        say(c, 1.45, top - k * h, rf"$-{h}$", pos="left", size="small")
    for x, couple in ((3.0, (("Mg", "C"), ("Zn", "Cl"))), (8.0, (("Mg", "Cl"), ("Zn", "C")))):
        at = 0.0
        for metal, other in couple:
            g = gain(metal, other)
            hue = CARBON if other == "C" else CHLORINE
            c.rounded_rect(x, top - k * (at + g), x + 2.4, top - k * at, 0.03, color=hue, width=1.0, fill=tint(hue, 0.65))
            say(c, x + 1.2, top - k * (at + g / 2), f"{ce(f'{metal}-{other}')}  {g:.0f}")
            at += g
        c.segment((x, top - k * at), (x + 2.4, top - k * at), color="ink", width=2.0)
        say(c, x + 1.2, 0.55, f"together {at:.0f}")
        if x < 5:
            left = at
            c.segment((x + 2.4, top - k * at), (12.1, top - k * at), color="ink", width=0.9, dash="dashed")
    say(c, 11.75, 2.1, "40 lower", color=OTHER)
    c.arrow((10.75, top - k * left), (10.75, top - k * at), color=OTHER, width=1.4)
    c.segment((10.4, top - k * at), (11.1, top - k * at), color=OTHER, width=0.9)


@figure("i3-09-lead-tin-mercury", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three fields for tin, mercury and lead. The differences to carbon are 0.59, 0.55 and 0.22. For all three: no line for fire by itself, no line for water, "
            "fatal on the skin.")
def quiet(c):
    page(c, FULL, 1.95)
    for k, (s, name) in enumerate((("Sn", "tetramethyltin"), ("Hg", "dimethylmercury"), ("Pb", "tetramethyllead"))):
        x = 0.2 + 4.45 * k
        panel(c, x, 0.2, x + 4.2, 4.75)
        say(c, x + 2.1, 4.3, bold(name))
        for i, t in enumerate((rf"difference to carbon {EN['C'] - EN[s]:.2f}", "no fire by itself", "no reaction with water")):
            say(c, x + 2.1, 3.55 - 0.6 * i, t, color="mutedtext" if not i else "ink")
        c.rounded_rect(x + 0.3, 0.5, x + 3.9, 1.6, 0.1, color="#7E22CE", width=1.1, fill=tint("#7E22CE", 0.75))
        words(c, x + 2.1, 1.28, ("fatal: it goes", "through the skin"), step=0.45)


@figure("i3-09-story-of-a-warning", size=(FULL, 2.15), aspect="auto", kind="story",
        alt="Three fields. What people believed: a latex glove protects. What happened: a few drops on a glove in August 1996, the first signs after five months, death on 8 June 1997. "
            "What the test showed: through latex in less than 15 seconds.")
def warning(c):
    page(c, FULL, 2.15)
    for k, (title, lines) in enumerate((("What people believed", ("A glove of latex", "protects the hand.", "", "The rules said so.")),
                                        ("What happened", ("August 1996: a few drops", "on the glove", "five months later: first signs", "8 June 1997: she dies")),
                                        ("What the test showed", ("It goes through latex", "in less than 15 seconds.", "", "The rules were changed.")))):
        x = 0.1 + 4.6 * k
        panel(c, x, 0.3, x + 4.1, 5.2, fill=SOFT if k != 1 else "white")
        say(c, x + 2.05, 4.7, bold(title))
        words(c, x + 2.05, 3.75, lines, step=0.72, size="small" if k == 1 else "normalsize")
        if k < 2:
            c.arrow((x + 4.13, 2.75), (x + 4.57, 2.75), color=EDGE, width=1.4)
