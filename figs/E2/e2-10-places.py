"""E2, Chapter 10: the three places side by side, the metals in the periodic table, the way of mercury through a bay and a lake, the hands
of a treaty, an invented bay, an error, and a lake with two sources."""

from _e2_10 import (
    AIR,
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    MUD,
    RUST,
    SOIL,
    STUFF,
    WATER,
    WET,
    boat,
    card,
    cat,
    chimney,
    cloud,
    cross_out,
    figure,
    fish,
    glass,
    ground,
    lines,
    math,
    np,
    page,
    person,
    pump,
    shell,
    sign,
    smoke,
    stone,
    tint,
    words,
)
from chb.figlib import elements, ptable

SKIN, METAL = "#E7C79A", "#9CA3AF"


def works(c, x, y, s=1.0):
    """A factory that stands on (x, y), 1.6 s wide. Gives the mouth of its pipe on the right."""
    c.polygon([(x - 0.8 * s, y), (x + 0.6 * s, y), (x + 0.6 * s, y + 0.7 * s), (x + 0.2 * s, y + 0.95 * s), (x + 0.2 * s, y + 0.7 * s), (x - 0.2 * s, y + 0.95 * s), (x - 0.2 * s, y + 0.7 * s),
               (x - 0.8 * s, y + 0.95 * s)], color=INK, fill="#CBD5E1", width=1.0)
    chimney(c, x - 0.55 * s, y + 0.8 * s, 0.75 * s, 0.24 * s)
    c.polygon([(x + 0.6 * s, y + 0.1 * s), (x + 0.95 * s, y + 0.1 * s), (x + 0.95 * s, y + 0.28 * s), (x + 0.6 * s, y + 0.28 * s)], color=INK, fill=METAL, width=0.8)
    return x + 0.95 * s, y + 0.19 * s


def place(c, what, x, y):
    """A small picture of one of the three places, about 2.6 wide and 1.7 high, with its middle at (x, y)."""
    if what == "bay":
        c.polygon([(x + 0.05, y - 0.85), (x + 1.4, y - 0.85), (x + 1.4, y - 0.2), (x + 0.05, y - 0.2)], color=None, fill=WET, layer=FILL)
        ground(c, x - 1.4, x + 0.05, y - 0.25, low=0.6)
        works(c, x - 0.72, y - 0.25, 0.85)
        c.path([(x + 0.1, y - 0.12), (x + 0.3, y - 0.2), (x + 0.35, y - 0.4)], color=STUFF, width=1.8)
        c.segment((x + 0.05, y - 0.2), (x + 1.4, y - 0.2), color=WATER, width=1.0)
        fish(c, x + 0.85, y - 0.57, 0.26)
        boat(c, x + 0.95, y - 0.18, 0.4)
    elif what == "pipe":
        c.circle((x - 0.35, y - 0.1), 0.72, color=INK, fill=METAL, width=1.1)
        c.circle((x - 0.35, y - 0.1), 0.5, color=SOIL, fill=SKIN, width=0.6)
        c.circle((x - 0.35, y - 0.1), 0.42, color=WATER, fill=WET, width=0.6)
        for a, b in ((-0.5, 0.05), (-0.22, -0.2), (-0.4, -0.3)):
            c.point((x + a, y + b), color=STUFF, r=1.8)
        glass(c, x + 1.0, y - 0.82, 0.62, 0.95, 0.7)
    else:
        ground(c, x - 1.4, x + 1.4, y + 0.02, low=0.87)
        c.segment((x - 0.1, y + 0.02), (x - 0.1, y - 0.68), color=INK, width=2.2)
        pump(c, x - 0.1, y + 0.02, 0.62)
        for a, b in ((-0.95, -0.3), (-0.5, -0.62), (0.35, -0.55), (0.85, -0.3), (1.15, -0.65)):
            stone(c, x + a, y + b, 0.13, 3, fill=tint(RUST, 0.35), color=RUST, width=0.6)
            c.point((x + a + 0.12, y + b + 0.1), color=STUFF, r=1.6)


PLACES = (("bay", "Minamata", "mercury"), ("pipe", "Flint", "lead"), ("well", "Bangladesh", "arsenic"))


def table(c, high, rows, top, step, left=2.9, wide=3.45, first=0.25):
    """The three places as columns, and a question for each row. A cell that is None is an empty box with a mark."""
    for k, (what, name, metal) in enumerate(PLACES):
        m = left + wide * (k + 0.5)
        place(c, what, m, high - 1.05)
        words(c, m, high - 2.3, name)
        words(c, m, high - 2.75, metal, STUFF, size=FINE)
    for i, (ask, cells) in enumerate(rows):
        y = top - step * i
        c.segment((first, y + step / 2), (left + 3 * wide, y + step / 2), color="light", width=0.8, layer=BACK)
        lines(c, first, y + 0.22 * (len(ask) - 1), ask, 0.44, size=FINE, color=COMPUTED)
        for k, cell in enumerate(cells):
            m = left + wide * (k + 0.5)
            if cell is None:
                c.path([(m - 1.5, y - 0.44), (m + 1.5, y - 0.44), (m + 1.5, y + 0.44), (m - 1.5, y + 0.44)], closed=True, color=STUFF, width=1.2, dash="dashed")
                words(c, m, y, "?", STUFF, size="large")
                continue
            for j, line in enumerate(cell):
                words(c, m, y + 0.21 * (len(cell) - 1) - 0.42 * j, line, size=FINE)


@figure("e2-10-look-here-first", size=(FULL, 3.4), kind="drawing",
        alt="Three places as columns: Minamata with mercury, Flint with lead, Bangladesh with arsenic, each with a small picture. Four questions as rows: where did the metal sit, what set it free, how did it reach people, what closed the way. Two boxes have a question mark: what set the lead free in Flint, and what closed the way in Bangladesh.")
def look(c):
    page(c, FULL, 3.4)
    table(c, 8.45, ((("Where did", "the metal sit?"), (("in a tank of", "a factory"), ("in the wall of", "a lead pipe"), ("on grains of rust", "in the ground"))),
                    (("What set", "it free?"), (("a pipe into", "the bay"), None, ("microbes that", "use up the rust"))),
                    (("How did it", "reach people?"), (("fish and", "mussels"), ("water from", "the tap"), ("water from", "the well"))),
                    (("What closed", "the way?"), (("the process", "was given up"), ("another water,", "with phosphate"), None))), 4.85, 1.18)


@figure("e2-10-summary-three-cases", size=(FULL, 3.4), kind="drawing",
        alt="Three places as columns with a small picture each. The form: methylmercury; lead ions and flakes; arsenite. What held it: a tank and later the mud; a skin of lead salts; rust, iron(III). What opened the way: waste water into the bay; water without phosphate; no oxygen and old plants. What helps: close the pipe and wait for the mud; phosphate and new pipes; test each well and go deeper.")
def summary(c):
    page(c, FULL, 3.4)
    table(c, 8.45, ((("the form", "that came"), (("methylmercury",), ("lead ions", "and flakes"), ("arsenite",))),
                    (("what had", "held it"), (("a tank, and", "later the mud"), ("a skin of", "lead salts"), ("rust, iron(III)",))),
                    (("what opened", "the way"), (("waste water", "into the bay"), ("water without", "phosphate"), ("old plants, and", "no oxygen"))),
                    (("what helps",), (("close the pipe,", "deal with the mud"), ("phosphate, and", "other pipes"), ("test each well,", "go deeper")))), 4.85, 1.18)


@figure("e2-10-metals-on-the-table", size=(FULL, 3.5), kind="drawing",
        alt="A small periodic table with four coloured cells: iron in group 8, arsenic in group 15 below phosphorus, mercury in group 12 and lead in group 14 of the sixth row. Below, four rows with the forms: iron as rust or as the ion with two charges; arsenic as arsenate or arsenite; mercury as sulfide, as metal, as ion and with a methyl group; lead as carbonate or phosphate and as ion.")
def metals(c):
    page(c, FULL, 3.5)
    inks = {"Fe": RUST, "As": "#4D7C0F", "Hg": STUFF, "Pb": "#475569"}
    w, h, x0, y0 = 0.56, 0.52, 1.35, 8.55
    for s in elements.SYMBOLS:
        g, p = ptable.cell(s)
        if p < -7:
            continue
        x, y = x0 + w * g, y0 + h * p
        c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], color="muted", fill=inks.get(s, "white"), width=0.6)
        if s in inks:
            words(c, x, y, f"\\textbf{{{s}}}", "white", size=FINE)
        elif s == "P":
            words(c, x, y, s, size=FINE)
    rows = (("Fe", "iron", "rust, iron(III): stays", r"$\mathrm{Fe^{2+}}$: dissolves"), ("As", "arsenic", "arsenate: holds on to rust", "arsenite: stays in the water"),
            ("Hg", "mercury", r"$\mathrm{HgS}$: stays in stone and mud", r"$\mathrm{Hg}$, $\mathrm{Hg^{2+}}$, $\mathrm{CH_3Hg^+}$: travel"), ("Pb", "lead", "carbonate, phosphate: stay", r"$\mathrm{Pb^{2+}}$ and flakes: travel"))
    for k, (s, name, stays, moves) in enumerate(rows):
        y = 3.55 - 0.95 * k
        c.polygon([(0.3, y - 0.3), (0.95, y - 0.3), (0.95, y + 0.3), (0.3, y + 0.3)], color="muted", fill=inks[s], width=0.6)
        words(c, 0.625, y, f"\\textbf{{{s}}}", "white", size=FINE)
        words(c, 1.2, y, name, pos="right")
        words(c, 3.0, y, stays, pos="right", size=FINE)
        words(c, 8.2, y, moves, pos="right", size=FINE)


@figure("e2-10-bay-as-boxes", size=(FULL, 2.9), kind="drawing",
        alt="Five boxes in a row, joined by red arrows: the factory with its pipe, the mud of the bay, mussels and small fish, larger fish, and people and cats. Below the boxes: some of the mercury as a methyl compound; 2 kilograms in a tonne of mud at the canal in 1959; they live in the mud or beside it; they eat the small ones; fish on the table each day.")
def boxes(c):
    page(c, FULL, 2.9)
    names = (("the factory",), ("the mud",), ("mussels, small fish",), ("larger fish",), ("people and cats",))
    said = (("a part leaves as", "a methyl compound"), ("2 kg in a tonne,", "at the canal, 1959"), ("live in the mud", "or beside it"), ("eat the", "small ones"), ("ate the catch", "each day"))
    w, gap = 2.3, 0.4
    for k in range(5):
        x0 = 0.2 + (w + gap) * k
        m = x0 + w / 2
        card(c, x0, 2.4, x0 + w, 5.6, color=(GREY, SOIL, LIFE, LIFE, INK)[k], fill=("white", tint(MUD, 0.75), WET, WET, "white")[k])
        words(c, m, 6.0, names[k][0], size=FINE)
        for j, line in enumerate(said[k]):
            words(c, m, 1.85 - 0.44 * j, line, size=FINE)
        if k:
            c.arrow((x0 - gap + 0.02, 4.0), (x0 - 0.02, 4.0), color=STUFF, width=2.2)
        if k == 0:
            works(c, m - 0.05, 3.3, 1.1)
        elif k == 1:
            for a, b, r in ((-0.7, 3.0, 0.18), (0.5, 2.85, 0.22), (0.0, 3.5, 0.16), (-0.6, 4.6, 0.2), (0.7, 4.3, 0.17)):
                stone(c, m + a, b, r, 3, fill=tint(MUD, 0.3), color=MUD, width=0.6)
            for a, b in ((-0.85, 3.6), (-0.3, 2.85), (0.35, 3.25), (0.85, 3.5), (0.1, 4.15), (-0.3, 5.1), (0.55, 4.95), (0.95, 2.75), (-0.75, 4.1)):
                c.point((m + a, b), color=STUFF, r=2.0)
        elif k == 2:
            shell(c, m - 0.45, 2.85, 0.35)
            shell(c, m + 0.45, 2.95, 0.3)
            fish(c, m - 0.25, 4.0, 0.36)
            fish(c, m + 0.2, 4.85, 0.33)
        elif k == 3:
            fish(c, m - 0.2, 4.0, 0.72)
        else:
            person(c, m - 0.45, 2.75, 1.35)
            cat(c, m + 0.5, 2.75, 0.55)


@figure("e2-10-mud-makes-methyl", size=(FULL, 3.4), kind="drawing",
        alt="A lake cut open. From the air Hg2+ falls with rain and leaves. It goes down into dark mud without oxygen. There bacteria turn a part of it into CH3Hg+, and an arrow leads some of it back. One part meets sulfur and settles as HgS. An arrow leads the methyl compound up to a small fish and a larger fish.")
def mud(c):
    page(c, FULL, 3.4)
    c.polygon([(0.2, 2.9), (13.25, 2.9), (13.25, 6.3), (0.2, 6.3)], color=None, fill=WET, layer=FILL)
    c.polygon([(0.2, 0.2), (13.25, 0.2), (13.25, 2.9), (0.2, 2.9)], color=None, fill=tint(MUD, 0.5), layer=FILL)
    c.segment((0.2, 6.3), (13.25, 6.3), color=WATER, width=1.3)
    c.segment((0.2, 2.9), (13.25, 2.9), color=SOIL, width=1.1)
    cloud(c, 2.3, 7.75, 0.75)
    for a in (-0.35, 0.05, 0.45):
        c.segment((2.3 + a, 7.25), (2.2 + a, 6.85), color=WATER, width=1.0)
    words(c, 3.2, 7.75, "mercury comes through the air", AIR, pos="right", size=FINE)
    words(c, 3.2, 7.3, "and falls with rain and leaves", AIR, pos="right", size=FINE)
    words(c, 13.0, 5.9, "the water", WATER, pos="left", size=FINE)
    words(c, 13.0, 0.5, "the mud, without oxygen", SOIL, pos="left", size=FINE)
    c.arrow((2.3, 6.7), (2.3, 5.05), color=STUFF, width=2.2)
    words(c, 2.3, 4.7, r"$\mathrm{Hg^{2+}}$", STUFF)
    c.arrow((2.3, 4.3), (2.3, 2.2), color=STUFF, width=2.2)
    words(c, 2.3, 1.85, r"$\mathrm{Hg^{2+}}$", STUFF)
    c.arrow((3.0, 2.0), (7.6, 2.0), color=STUFF, width=1.8)
    c.arrow((7.6, 1.65), (3.0, 1.65), color=GREY, width=1.0)
    for a, t in ((4.6, 15), (5.4, -20), (6.2, 10)):
        r = math.radians(t)
        u = np.linspace(0, 2 * math.pi, 40)
        p = [(0.3 * math.copysign(abs(math.cos(v)) ** 0.7, math.cos(v)), 0.15 * math.sin(v)) for v in u]
        c.polygon([(a + q * math.cos(r) - s * math.sin(r), 2.4 + q * math.sin(r) + s * math.cos(r)) for q, s in p], color=LIFE, fill=tint(LIFE, 0.5), width=1.0)
    words(c, 5.4, 3.2, "some kinds of bacteria", LIFE, size=FINE)
    words(c, 5.4, 1.3, "some goes back", size=FINE)
    words(c, 8.5, 1.85, r"$\mathrm{CH_3Hg^+}$", STUFF)
    c.arrow((2.3, 1.5), (2.3, 0.85), color=SOIL, width=1.4)
    words(c, 2.3, 0.52, r"$\mathrm{HgS}$ settles", SOIL, size=FINE)
    c.arrow((8.5, 2.3), (8.5, 3.7), color=STUFF, width=1.8)
    fish(c, 8.6, 4.15, 0.36)
    c.arrow((9.4, 4.35), (10.2, 4.65), color=STUFF, width=1.4)
    fish(c, 11.2, 4.8, 0.65)


def hand(c, x, y, s=0.32, color=COMPUTED):
    """A hand that says stop, with its palm at (x, y)."""
    c.rounded_rect(x - 0.5 * s, y - 0.65 * s, x + 0.5 * s, y + 0.4 * s, 0.16 * s, color=color, width=1.0, fill=tint(color, 0.55))
    for k, high in enumerate((0.75, 1.0, 1.0, 0.8)):
        a = x - 0.5 * s + 0.25 * s * k
        c.rounded_rect(a + 0.015, y + 0.3 * s, a + 0.25 * s - 0.015, y + 0.4 * s + high * s, 0.09 * s, color=color, width=1.0, fill=tint(color, 0.55))
    c.path([(x + 0.5 * s, y - 0.35 * s), (x + 0.92 * s, y + 0.05 * s), (x + 0.88 * s, y + 0.32 * s), (x + 0.5 * s, y + 0.05 * s)], closed=True, color=color, width=1.0, fill=tint(color, 0.55))


@figure("e2-10-convention", size=(FULL, 2.9), kind="drawing",
        alt="Six cards with a hand on each: new mines, trade, lamps and thermometers, works, small gold mines, coal. An arrow runs from the first card to the last ones and on to air, land and water.")
def treaty(c):
    page(c, FULL, 2.9)
    cards = (("the mine", "no new ones", 0, 1), ("the trade", "only with a permission", 1, 1), ("lamps, thermometers", "less or none in them", 2, 1),
             ("works", "other ways to make it", 0, 0), ("small gold mines", "a plan for less", 1, 0), ("coal", "clean the smoke", 2, 0))
    for name, does, i, j in cards:
        x0, y0 = 0.2 + 3.55 * i, 0.6 + 3.2 * j
        card(c, x0, y0, x0 + 3.2, y0 + 2.75, color=COMPUTED, fill=tint(COMPUTED, 0.93))
        hand(c, x0 + 1.55, y0 + 1.75, 0.55)
        words(c, x0 + 1.6, y0 + 0.88, name)
        words(c, x0 + 1.6, y0 + 0.4, does, size=FINE)
    for y in (1.95, 5.15):
        c.arrow((10.65, y), (11.5, y), color=STUFF, width=2.2)
    for k, (what, name) in enumerate((("air", "air"), ("soil", "land"), ("water", "water"))):
        sign(c, what, 12.05, 5.5 - 1.9 * k, 0.36)
        words(c, 12.6, 5.5 - 1.9 * k, name, pos="right", size=FINE)


@figure("e2-10-check-bay", size=(FULL, 2.8), kind="drawing",
        alt="A bay from above with a factory on its shore and four places. A, close to the factory, 900 milligrams per kilogram. B, a little further, 300. C, further out, 60. D, at the mouth of the bay, 8. The numbers are invented.")
def bay(c):
    page(c, FULL, 2.8)
    t = np.linspace(0, 1, 80)
    coast = [(13.25, 6.2 - 0.0)] + [(13.25 - 11.6 * s, 6.2 - 0.35 * math.sin(3 * math.pi * s)) for s in t] + [(1.65 - 0.5 * math.sin(math.pi * s), 6.2 - 5.4 * s) for s in t] + [(1.65 + 11.6 * s, 0.8 + 0.3 * math.sin(4 * math.pi * s)) for s in t]
    c.polygon([(0.2, 0.2), (13.25, 0.2), (13.25, 6.9), (0.2, 6.9)], color=None, fill="#E8E2D0", layer=BACK)
    c.polygon(coast, color=None, fill=WET, layer=FILL)
    c.path(coast[1:], color=WATER, width=1.2)
    works(c, 0.95, 3.4, 0.6)
    words(c, 1.05, 2.95, "factory", size=FINE)
    for name, x, y, v in (("A", 2.6, 3.7, 900), ("B", 4.6, 2.6, 300), ("C", 7.6, 4.1, 60), ("D", 11.6, 3.2, 8)):
        c.point((x, y), color=STUFF, r=3.0, hollow=True)
        words(c, x, y + 0.5, name)
        words(c, x, y - 0.48, f"{v} mg/kg", STUFF, size=FINE)
    words(c, 12.95, 5.2, "to the open sea", WATER, pos="left", size=FINE)
    c.arrow((11.5, 4.75), (12.95, 4.75), color=WATER, width=1.2)
    words(c, 12.95, 1.45, "invented", GREY, pos="left", size=FINE)


@figure("e2-10-error-one-poison", size=(FULL, 2.7), kind="drawing",
        alt="Above, an arrow from a mercury atom to an empty box with the word nothing, crossed out. Below, a mercury atom with arrows to four forms: with sulfur in mud, as a vapour in the air, as an ion in water, and with a carbon atom in a fish. One atom before and one atom after.")
def error(c):
    page(c, FULL, 2.7)
    ball = lambda x, y, r=0.34: elements.atom(c, (x, y), "Hg", r)
    ball(4.2, 6.05)
    c.arrow((4.8, 6.05), (8.1, 6.05), color=GREY, width=2.0)
    c.path([(8.4, 5.6), (10.0, 5.6), (10.0, 6.5), (8.4, 6.5)], closed=True, color=GREY, width=1.0, dash="dashed")
    words(c, 9.2, 6.05, "nothing", GREY)
    cross_out(c, 5.7, 5.55, 7.0, 6.55)
    c.segment((0.2, 5.05), (13.25, 5.05), color="light", width=1.0, layer=BACK)
    ball(1.1, 2.6, 0.4)
    words(c, 1.1, 1.8, "one atom", size=FINE)
    forms = (("soil", r"$\mathrm{HgS}$ in the mud"), ("air", r"$\mathrm{Hg}$ in the air"), ("water", r"$\mathrm{Hg^{2+}}$ in the water"), ("life", r"$\mathrm{CH_3Hg^+}$ in a fish"))
    for k, (what, name) in enumerate(forms):
        y = 4.35 - 1.12 * k
        c.arrow((1.75, 2.6 + 0.12 * (1.5 - k)), (5.0, y), color=INK, width=1.3)
        ball(5.55, y, 0.32)
        sign(c, what, 6.6, y, 0.3)
        words(c, 7.2, y, name, pos="right")
    c.path([(11.0, 4.6), (11.25, 4.6), (11.25, 0.75), (11.0, 0.75)], color=COMPUTED, width=1.2)
    lines(c, 11.45, 2.9, ("still", "one atom"), 0.46, color=COMPUTED, size=FINE)


@figure("e2-10-problem-two-sources", size=(FULL, 2.6), kind="drawing",
        alt="A lake from the side. From a chimney an arrow A, 60 grams a year, leads into the water. From old mud at the ground an arrow R0, 40 grams a year, leads up. On the right the water flows out. In the lake stands S, with a residence time of 0.25 years. The numbers are invented.")
def two(c):
    page(c, FULL, 2.6)
    x0, x1, low, top = 3.6, 11.0, 1.2, 4.2
    c.polygon([(x0, top), (x0 + 0.7, low), (x1 - 0.7, low), (x1, top)], color=None, fill=WET, layer=FILL)
    c.polygon([(x0 + 0.7, low), (x1 - 0.7, low), (x1 - 1.0, low - 0.65), (x0 + 1.0, low - 0.65)], color=SOIL, fill=tint(MUD, 0.4), width=0.8)
    c.segment((x0, top), (x1, top), color=WATER, width=1.3)
    c.path([(0.2, top), (x0, top), (x0 + 0.7, low)], color=SOIL, width=1.4)
    c.path([(13.2, top - 0.25), (x1 - 0.06, top - 0.25), (x1 - 0.7, low)], color=SOIL, width=1.4)
    a, b = chimney(c, 1.3, top, 1.25, 0.36)
    smoke(c, a, b, 1.6, 0.55, 0.4)
    c.arrow((3.3, 5.6), (5.2, 4.35), color=STUFF, width=2.6)
    words(c, 4.7, 5.35, "$A$ = 60 g in a year", STUFF, pos="right")
    c.arrow((7.3, 0.95), (7.3, 2.1), color=STUFF, width=1.9)
    words(c, 7.55, 1.75, "$R_0$ = 40 g in a year", STUFF, pos="right", size=FINE)
    words(c, 7.3, 0.78, "old mud", size=FINE)
    words(c, 6.0, 3.45, r"$S$, for $\tau$ = 0.25 years")
    c.arrow((10.4, 3.95), (12.6, 3.95), color=STUFF, width=2.4)
    words(c, 11.9, 4.4, "outflow", pos="center", size=FINE)
    words(c, 13.1, 0.4, "invented", GREY, pos="left", size=FINE)
