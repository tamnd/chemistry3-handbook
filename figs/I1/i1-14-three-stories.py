"""I1, Chapter 14, Section 14.3. The sheet for a claim, salt, fertilizer, the salt lake, the can, the scrap, reserves over use, two graphs of one thing."""

from _i1_14 import (BLUE, BROWN, FULL, GREEN, GREY, LITHIUM, MARK, PHOSPHATE, RED, UNDER, VIOLET, WRONG, box, card, dot, frame, label, lines, math, np, page, person, text, tint)

from chb.figlib import figure


def oval(c, x, y, a, b, turn=0.0, **kw):
    """An ellipse with half axes a and b."""
    t = np.linspace(0, 2 * math.pi, 61)
    c.path([(x + a * math.cos(u) * math.cos(turn) - b * math.sin(u) * math.sin(turn), y + a * math.cos(u) * math.sin(turn) + b * math.sin(u) * math.cos(turn)) for u in t[:-1]],
           closed=True, **kw)


@figure("i1-14-balance-of-a-claim", size=(FULL, 2.6), kind="drawing",
        alt="A sheet with five lines. Claim: without fertilizer we would starve. Number: almost half of all people. Source: an estimate in a paper of 2013. Doubt: nobody can try it, and people could eat other things. "
            "Who gains, who pays: people who eat gain, and people who fish where the river ends pay.")
def balance(c):
    page(c, FULL, 2.6)
    card(c, 0.2, 0.2, 13.25, 6.4, "ink", "#FFFDF7", width=1.0)
    rows = (("claim", "``Without fertilizer we would starve.''", None), ("number", "almost half of all people", None), ("source", "an estimate in a paper of 2013", None),
            ("doubt", "Nobody can try it out. Could we eat other things?", None), ("who gains, who pays", "gains: everybody who eats", "pays: people who fish where the river ends"))
    y = 6.0
    for k, (name, a, b) in enumerate(rows):
        h = 1.55 if b else 1.02
        if b:
            box(c, 0.25, 0.25, 13.2, y + 0.08, None, tint(RED, 0.9), 0, layer=UNDER)
        text(c, 0.55, y - 0.4, rf"\strut {name}", RED if b else MARK, "right")
        text(c, 4.6, y - 0.4, rf"\strut {a}", "ink", "right")
        if b:
            text(c, 4.6, y - 1.0, rf"\strut {b}", "ink", "right")
        else:
            c.segment((0.45, y - 0.9), (13.0, y - 0.9), color="muted", width=0.4)
        y -= h
    c.segment((4.3, 0.45), (4.3, 6.15), color="muted", width=0.4)


# grams of sodium a day in 2010 with the interval of the study
SODIUM = (("Central Asia", 5.51, 5.11, 5.95), ("Japan and rich neighbours", 5.00, 4.85, 5.16), ("East Asia", 4.80, 4.59, 5.02), ("Viet Nam", 4.59, 3.81, 5.46), ("Eastern Europe", 4.18, 3.95, 4.41),
          ("the world", 3.95, 3.89, 4.01), ("Western Europe", 3.81, 3.72, 3.91), ("United States, Canada", 3.62, 3.52, 3.72), ("Oceania", 2.48, 2.18, 2.80), ("Eastern Africa", 2.18, 2.05, 2.32))
SALT = 58.44 / 22.99


@figure("i1-14-salt-in-food", size=(FULL, 3.2), kind="graph",
        alt="Ten bars, grams of salt a day for the mean adult in 2010. Central Asia 14, Japan and rich neighbours 13, East Asia 12, Viet Nam 12, Eastern Europe 11, the world 10, Western Europe 10, United States and Canada 9, Oceania 6, "
            "Eastern Africa 6. A line at 6 g is the advice of the United Kingdom. Nine bars go past it.")
def salt_food(c):
    page(c, FULL, 3.2)
    x0, k, dy = 4.6, 0.52, 0.62
    for v in range(0, 17, 4):
        u = x0 + k * v
        c.segment((u, 1.1), (u, 7.3), color="muted", width=0.9 if v == 0 else 0.35, dash="solid" if v == 0 else "dotted", layer=UNDER)
        label(c, u, 0.75, str(v), "ink", "center")
    for i, (n, m, a, b) in enumerate(SODIUM):
        y = 7.0 - dy * i
        col = RED if n == "the world" else BLUE
        text(c, x0 - 0.2, y, n, col if n == "the world" else "ink", "left")
        box(c, x0, y - 0.2, x0 + k * SALT * m, y + 0.2, col, tint(col, 0.6), 0.8)
        c.segment((x0 + k * SALT * a, y), (x0 + k * SALT * b, y), color="ink", width=1.0)
        for e in (a, b):
            c.segment((x0 + k * SALT * e, y - 0.1), (x0 + k * SALT * e, y + 0.1), color="ink", width=1.0)
    c.segment((x0 + 6 * k, 1.1), (x0 + 6 * k, 7.45), color=MARK, width=1.6)
    label(c, x0 + 6 * k, 7.78, "advice: no more than 6 g", MARK, "center")
    label(c, 13.35, 0.2, "grams of salt a day", "muted", "left")


@figure("i1-14-salt-two-sides", size=(FULL, 2.7), kind="story",
        alt="In the middle a packet of salt with iodine. An arrow with the words helps against goes to the left, to a head with a swollen neck: too little iodine. An arrow with the words adds to goes to the right, to a blood vessel with a thick arrow of blood that pushes on the wall: too much salt.")
def salt_sides(c):
    page(c, FULL, 2.7)
    box(c, 5.75, 1.2, 7.75, 4.7, "ink", "#EAF2FB", 1.2)
    c.polygon([(5.75, 4.7), (6.1, 5.15), (7.4, 5.15), (7.75, 4.7)], color="ink", fill="#D5E4F5", width=1.2)
    text(c, 6.75, 3.4, r"\textbf{salt}")
    label(c, 6.75, 2.85, "with iodine", "ink", "center")
    # the head with its neck, from the side of the table
    skin = "#F0D9C4"
    c.path([(1.75, 1.35), (1.85, 2.35), (1.85, 3.1), (3.05, 3.1), (3.05, 2.35), (3.15, 1.35)], closed=True, color="ink", fill=skin, width=1.0)
    oval(c, 2.45, 4.0, 0.9, 1.15, color="ink", fill=skin, width=1.0)
    for s in (-1, 1):
        oval(c, 2.45 + 0.33 * s, 2.25, 0.42, 0.5, color=RED, fill=tint(RED, 0.6), width=1.2)
        c.circle((2.45 + 0.33 * s, 4.15), 0.06, color="ink", fill="ink")
    c.segment((2.2, 3.5), (2.7, 3.5), color="ink", width=1.0)
    c.arrow((5.5, 3.0), (3.7, 3.0), color=VIOLET, width=1.6)
    label(c, 4.6, 3.35, "helps against", VIOLET, "center")
    text(c, 2.6, 6.2, "too little iodine")
    label(c, 2.6, 0.7, "the gland in the neck swells", RED, "center")
    # the vessel
    box(c, 9.7, 2.1, 13.1, 4.2, None, tint(RED, 0.75), 0)
    for y in (2.1, 4.2):
        c.segment((9.7, y), (13.1, y), color="ink", width=3.0)
    c.arrow((9.9, 3.15), (12.95, 3.15), color=RED, width=3.4)
    for x in (10.5, 11.4, 12.3):
        c.arrow((x, 3.4), (x, 4.05), color=RED, width=1.3)
        c.arrow((x, 2.9), (x, 2.25), color=RED, width=1.3)
    c.arrow((8.0, 3.0), (9.45, 3.0), color=VIOLET, width=1.6)
    label(c, 8.72, 3.35, "adds to", VIOLET, "center")
    text(c, 11.3, 6.2, "too much salt")
    label(c, 11.3, 0.7, "the blood pushes harder on the wall", RED, "center")


@figure("i1-14-fertilizer-two-sides", size=(FULL, 2.8), kind="drawing",
        alt="Left: thirty heads in five rows, fourteen of them coloured. They live on nitrogen from factories. Right: four bars. Rivers brought 19 million tonnes of nitrogen to the sea in 1900 and 37 in 2000, "
            "and 2 million tonnes of phosphorus in 1900 and 4 in 2000.")
def field_sides(c):
    page(c, FULL, 2.8)
    for i in range(30):
        row, col = divmod(i, 6)
        person(c, 0.7 + 0.88 * col, 5.55 - 1.0 * row, 1.15, GREEN if i < 14 else "#CBD2DA")
    text(c, 2.9, 6.55, r"\strut 14 of 30 people")
    label(c, 2.9, 0.4, "live on nitrogen from factories", GREEN, "center")
    base, k = 1.35, 0.115
    c.segment((7.0, base), (13.2, base), color="ink", width=1.0)
    for x, v, year, col in ((7.6, 19, 1900, BLUE), (8.95, 37, 2000, BLUE), (10.8, 2, 1900, BROWN), (12.15, 4, 2000, BROWN)):
        box(c, x - 0.45, base, x + 0.45, base + k * v, col, tint(col, 0.6), 0.9)
        text(c, x, base + k * v + 0.25, str(v), col)
        label(c, x, base - 0.3, str(year), "ink", "center")
    text(c, 8.3, 0.4, r"\strut nitrogen", BLUE)
    text(c, 11.5, 0.4, r"\strut phosphorus", BROWN)
    text(c, 10.1, 6.55, r"\strut rivers bring to the sea, in Mt a year")


def flamingo(c, x, y, k=1.0):
    pink = "#E8839B"
    c.segment((x, y), (x, y + 0.42 * k), color=RED, width=0.8)
    c.segment((x + 0.1 * k, y), (x + 0.1 * k, y + 0.42 * k), color=RED, width=0.8)
    oval(c, x + 0.05 * k, y + 0.55 * k, 0.28 * k, 0.16 * k, 0.15, color=RED, fill=pink, width=0.7)
    neck = [(x + 0.27 * k, y + 0.6 * k), (x + 0.42 * k, y + 0.75 * k), (x + 0.3 * k, y + 0.95 * k), (x + 0.38 * k, y + 1.12 * k), (x + 0.52 * k, y + 1.08 * k)]
    c.path(neck, color=RED, width=1.5)
    c.circle((x + 0.47 * k, y + 1.1 * k), 0.07 * k, color=RED, fill=pink, width=0.6)


@figure("i1-14-brine-two-sides", size=(FULL, 3.0), kind="drawing",
        alt="A cut through a salt lake. On the right a mountain from which fresh water flows down under the ground. In the middle lies the white crust with brine below it, and a pump brings brine into three ponds on the left. "
            "Where the fresh water meets the brine there is a pool with three flamingos, and beside it stands a house.")
def brine(c):
    page(c, FULL, 3.0)
    land, top = "#E4D6C0", 3.6
    c.path([(0, 0.3), (0, top), (9.4, top), (10.6, 4.1), (11.6, 5.3), (12.5, 6.6), (13.46, 7.1), (13.46, 0.3)], closed=True, color=None, fill=land, width=0, layer=UNDER)
    c.path([(12.0, 5.88), (12.5, 6.6), (13.46, 7.1), (13.46, 6.3), (12.9, 6.1), (12.5, 5.75)], closed=True, color=None, fill="white", width=0)
    c.path([(0, top), (9.4, top), (10.6, 4.1), (11.6, 5.3), (12.5, 6.6), (13.46, 7.1)], color="ink", width=1.0)
    c.path([(0, 1.0), (0, 3.25), (7.4, 3.25), (6.5, 2.1), (5.6, 1.0)], closed=True, color=None, fill="#A9D3CF", width=0)                       # the brine
    c.path([(5.6, 1.0), (6.5, 2.1), (7.4, 3.25), (8.9, 3.25), (10.7, 3.6), (12.2, 4.6), (12.9, 4.6), (12.9, 1.0)], closed=True, color=None, fill="#BBD9F0", width=0)
    c.path([(5.6, 1.0), (6.5, 2.1), (7.4, 3.25)], color="ink", width=0.8, dash="dashed")
    box(c, 0, 3.25, 7.2, top, "ink", "white", 0.7)                                                                                               # the crust
    box(c, 7.35, 3.25, 8.9, top, BLUE, "#7FB6E6", 0.7)                                                                                          # the pool
    for k, fill in enumerate(("#CDE8F6", "#B9E0E0", "#DDEFC9")):
        x = 0.35 + 1.45 * k
        box(c, x, top, x + 1.25, top + 0.32, "ink", fill, 0.8)
    c.path([(5.1, 1.7), (5.1, 4.5), (4.3, 4.5), (4.3, 4.05)], color="ink", width=2.2)
    c.arrow((5.1, 1.7), (5.1, 2.7), color=RED, width=2.2)
    for x in (7.45, 8.0, 8.45):
        flamingo(c, x, 3.55, 1.0)
    box(c, 9.35, 3.6, 10.0, 4.15, "ink", "#F6E7C1", 0.8)
    c.polygon([(9.25, 4.15), (9.67, 4.6), (10.1, 4.15)], color="ink", fill=tint(RED, 0.4), width=0.8)
    c.arrow((12.3, 3.9), (10.6, 2.9), color=BLUE, width=1.8)
    c.arrow((10.2, 2.6), (8.5, 2.6), color=BLUE, width=1.8)
    label(c, 2.0, 2.1, "brine with lithium", "ink", "center")
    label(c, 9.4, 1.6, "fresh water", BLUE, "center")
    label(c, 2.45, 4.4, "ponds in the sun", "ink", "center")
    label(c, 5.35, 4.75, "pump", RED)
    label(c, 8.2, 5.2, "birds", RED, "center")
    label(c, 9.75, 5.0, "people", "ink", "center")
    label(c, 10.6, 6.6, "snow and rain", BLUE, "center")
    label(c, 6.75, 0.55, "Pumping on one side moves the border between the two waters.", "muted", "center")


@figure("i1-14-can-again", size=(5.03, 2.8), kind="drawing",
        alt="Left: a circle of four steps, can, collect, melt and sheet, with an arrow that leaves it: one of ten is lost in each round. Right: eleven bars that fall from 100 at the start to 35 after ten rounds.")
def can(c):
    page(c, 5.03, 2.8)
    x0, y0, r = 2.9, 3.4, 1.85
    for a, b in ((75, 15), (-15, -75), (-105, -165), (165, 105)):
        p = [(x0 + r * math.cos(math.radians(u)), y0 + r * math.sin(math.radians(u))) for u in np.linspace(a, b, 24)]
        c.path(p[:-3], color=MARK, width=2.2)
        c.arrow(p[-6], p[-1], color=MARK, width=2.2)
    box(c, x0 - 0.3, y0 + r - 0.5, x0 + 0.3, y0 + r + 0.5, "ink", "#D7DEE6", 1.0)
    for e in (-0.5, 0.5):
        oval(c, x0, y0 + r + e, 0.3, 0.1, color="ink", fill="#EEF2F6", width=0.8)
    label(c, x0 + r, y0, "collect", "ink", "center")
    label(c, x0, y0 - r, "melt", "ink", "center")
    label(c, x0 - r, y0, "sheet", "ink", "center")
    c.arrow((x0 + 1.55, y0 + 1.2), (x0 + 2.5, y0 + 2.0), color=RED, width=1.6)
    label(c, x0 + 1.4, y0 + 2.55, "1 of 10 is lost", RED)
    label(c, x0, y0, "9 of 10 stay", MARK, "center")
    f = frame(c, (-0.6, 10.6), (0, 108), (7.0, 1.2, 12.5, 5.2))
    c.segment(f(-0.6, 0), f(10.6, 0), color="ink", width=1.0)
    for n in range(11):
        v = 100 * 0.9 ** n
        p, q = f(n - 0.36, 0), f(n + 0.36, v)
        box(c, p[0], p[1], q[0], q[1], MARK, tint(MARK, 0.6), 0.7)
        if n in (0, 5, 10):
            label(c, (p[0] + q[0]) / 2, p[1] - 0.3, str(n), "ink", "center")
            label(c, (p[0] + q[0]) / 2, q[1] + 0.22, f"{v:.0f}", MARK, "center")
    label(c, 9.75, 0.4, "rounds", "muted", "center")
    label(c, 9.75, 6.3, "atoms still in the circle", "muted", "center")


@figure("i1-14-scrap-and-growth", size=(FULL, 3.0), kind="graph",
        alt="Four curves that fall from 100 percent. For a can of ten weeks the curve stays near 100. For a car of 15 years it is 64 percent at 3 percent of growth. For a thing of 30 years it falls faster, and for a house of 50 years it is 23 percent there.")
def scrap(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 6), (0, 1.05), (1.3, 1.1, 10.3, 6.9))
    f.axes("", "", xticks=range(7), xticklabels=[rf"{v}\,\%" for v in range(7)], yticks=[0, 0.25, 0.5, 0.75, 1], yticklabels=[rf"{v}\,\%" for v in (0, 25, 50, 75, 100)])
    g = np.linspace(0, 6, 80)
    for life, name, col, dy in ((10 / 52, "can, ten weeks", MARK, 0), (15, "car, 15 years", BLUE, 0), (30, "30 years", VIOLET, 0.08), (50, "house, 50 years", BROWN, -0.12)):
        share = (1 + g / 100) ** -life
        f.curve((g, share), color=col, width=2.0)
        p = f(6, share[-1])
        label(c, p[0] + 0.2, p[1] + dy, name, col)
    a, b = f(3, 0), f(3, 1.0)
    c.segment(a, b, color=GREY, width=0.9, dash="dashed")
    for life, col in ((15, BLUE), (50, BROWN)):
        v = 1.03 ** -life
        p = f(3, v)
        dot(c, p, col, 0.1)
        text(c, p[0] + 0.5, p[1] + 0.28, f"{100 * v:.0f}", col)
    label(c, 0.05, 7.35, "largest share of scrap", "muted")
    label(c, 10.4, 0.3, "growth of the use in a year", "muted", "left")


@figure("i1-14-misconception-runs-out", size=(5.03, 3.0), kind="graph",
        alt="Reserves over the use of a year in the editions of 2020, 2022 and 2025. Lithium: 221, 220 and 125 years. Phosphate rock: 288, 323 and 308. Two dashed lines show what a date would do: they lose one year in each year, and the points do not follow them.")
def runs_out(c):
    page(c, 5.03, 3.0)
    f = frame(c, (2019.5, 2025.6), (0, 360), (1.2, 1.0, 9.4, 6.8))
    f.axes("", "", xticks=[2020, 2022, 2025], xticklabels=["2020", "2022", "2025"], yticks=[0, 100, 200, 300])
    for vals, name, col in (([y for *_, y in LITHIUM], "lithium", BLUE), (PHOSPHATE, "phosphate rock", BROWN)):
        f.curve(([2020, 2025], [vals[0], vals[0] - 5]), color=WRONG, width=1.2, dash="dashed")
        f.curve(((2020, 2022, 2025), vals), color=col, width=1.8)
        for x, v in zip((2020, 2022, 2025), vals):
            p = f(x, v)
            dot(c, p, col, 0.11)
            text(c, p[0] + (0.28 if x == 2020 else 0), p[1] + (0.34 if col == BROWN or x == 2022 else -0.38), str(v), col)
        label(c, f(2025, vals[2])[0] + 0.55, f(2025, vals[2])[1], name, col)
    lines(c, 9.95, 4.55, "a true date would", "lose one year", "each year", color=WRONG)
    label(c, 0.05, 7.25, "reserves over the use of a year, in years", "muted")
    label(c, 9.6, 0.25, "edition of the sheets", "muted", "left")


@figure("i1-14-check-fair-graph", size=(FULL, 2.9), kind="graph",
        alt="Two graphs of the same three points, 77, 100 and 240 thousand tonnes of lithium in 2019, 2021 and 2024. In the left one the axis goes from 0 to 1000 and the line looks flat. In the right one it goes from 70 to 240, the frame is narrow and the line shoots up.")
def fair(c):
    page(c, FULL, 2.9)
    years, tonnes = [y for y, *_ in LITHIUM], [t / 1000 for _, t, *_ in LITHIUM]
    for (x0, x1), yr, ticks, name in (((1.1, 7.6), (0, 1000), (0, 250, 500, 750, 1000), "graph 1"), ((9.9, 12.6), (70, 245), (70, 100, 150, 200, 240), "graph 2")):
        f = frame(c, (2018.6, 2024.6), yr, (x0, 1.1, x1, 5.9))
        f.axes("", "", xticks=[2019, 2024], xticklabels=["2019", "2024"], yticks=ticks)
        f.curve((years, tonnes), color=BLUE, width=2.2)
        for a, b in zip(years, tonnes):
            dot(c, f(a, b), BLUE, 0.09)
        text(c, (x0 + x1) / 2, 7.0, name)
        label(c, x0 - 0.75, 6.5, "thousand tonnes", "muted")
