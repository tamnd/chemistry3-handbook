"""E2, Chapter 9: cards. The causes that can make a line fall, one row of a report, and the glass that is not empty."""

from _e2_09 import (
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    SOIL,
    STUFF,
    card,
    figure,
    glass,
    math,
    minus,
    np,
    page,
    plus,
    rows,
    spread,
    tint,
    words,
)


@figure("e2-09-clean-water-or-something-else", size=(FULL, 2.8), kind="drawing",
        alt="Six cards with arrows to one box in the middle, fewer deaths. Three cards on the left are works of the town: sand filters, chlorine, sewers. Three on the right would have come without them: more and better food, washed hands, better care of the ill.")
def causes(c):
    page(c, FULL, 2.8)
    card(c, 5.35, 2.5, 8.1, 3.9, color=STUFF, fill=tint(STUFF, 0.9), width=1.6)
    words(c, 6.73, 3.45, "fewer deaths")
    words(c, 6.73, 2.95, "each year")
    words(c, 6.73, 5.2, "?", STUFF, size="huge")
    for x0, title, names, color in ((0.25, "what the town built", ("sand filters", "chlorine", "sewers"), COMPUTED), (9.7, "what came as well", ("more and better food", "washed hands", "better care of the ill"), SOIL)):
        words(c, x0 + 1.75, 6.55, title, color)
        for k, name in enumerate(names):
            y = 5.2 - 2.0 * k
            card(c, x0, y - 0.5, x0 + 3.5, y + 0.5, color=color, fill=tint(color, 0.92))
            words(c, x0 + 1.75, y, name, size=FINE)
            left = x0 < 5
            c.arrow((x0 + 3.6 if left else x0 - 0.1, y), (5.25 if left else 8.2, 3.2 + 0.4 * (1 - k)), color=color, width=1.4)


@figure("e2-09-report-of-a-works", size=(FULL, 2.35), kind="drawing",
        alt="One row of a report with six cells: nitrate, mg per litre, 52, 18, 31 and 50. Above the cells stand what, in which unit, how often, the middle, the largest and the limit. Below each cell stands a question that you can ask.")
def report(c):
    page(c, FULL, 2.35)
    cells = (("what", "nitrate", ("the ion, or only", "its nitrogen?")), ("unit", "mg/L", ("or is it", "µg/L?")), ("how often", "52", ("once a week,", "or on one day?")),
             ("the middle", "18", ("what is a", "usual day?")), ("the largest", "31", ("in which month", "was it?")), ("the limit", "50", ("who set it,", "and why?")))
    w = 2.16
    for k, (head, value, ask) in enumerate(cells):
        x = 0.25 + w * (k + 0.5)
        words(c, x, 4.75, head, COMPUTED)
        c.polygon([(x - w / 2, 3.1), (x + w / 2, 3.1), (x + w / 2, 4.3), (x - w / 2, 4.3)], color=INK, fill="white", width=1.0)
        words(c, x, 3.7, value, size="large" if value.isdigit() else "small")
        c.segment((x, 2.95), (x, 2.45), color=GREY, width=0.7)
        for j, line in enumerate(ask):
            words(c, x, 2.1 - 0.44 * j, line, size=FINE)
    words(c, 6.73, 5.5, "Tap water of the town of Example, one year")
    words(c, 6.73, 0.6, "all numbers are invented", GREY, size=FINE)


# mass of one mole in g, charge, colour, formula
IONS = (("calcium", 40.08, 2, "#0369A1", r"$\mathrm{Ca^{2+}}$"), ("sodium", 22.99, 1, "#7C3AED", r"$\mathrm{Na^+}$"), ("magnesium", 24.31, 2, "#15803D", r"$\mathrm{Mg^{2+}}$"),
        ("potassium", 39.10, 1, "#A16207", r"$\mathrm{K^+}$"), ("hydrogencarbonate", 61.02, -1, "#6B7280", r"$\mathrm{HCO_3^-}$"), ("chloride", 35.45, -1, "#0F766E", r"$\mathrm{Cl^-}$"),
        ("nitrate", 62.00, -1, "#BE123C", r"$\mathrm{NO_3^-}$"), ("sulfate", 96.06, -2, "#B45309", r"$\mathrm{SO_4^{2-}}$"))
PER = 7                                   # ions in the drawing for each mmol in a litre


@figure("e2-09-error-clean-is-empty", size=(FULL, 3.0), kind="drawing",
        alt="Left, a glass with only small water molecules in it, crossed out. Right, a larger glass with coloured dots with plus and minus signs, and a list of how many there are: 9 calcium, 7 sodium, 1 magnesium, 1 potassium, 15 hydrogencarbonate, 10 chloride, 2 nitrate and 1 sulfate.")
def empty(c):
    page(c, FULL, 3.0)
    glass(c, 2.3, 1.4, 3.0, 4.6, 0.8)
    for k, (x, y) in enumerate(spread(26, 1.25, 1.75, 3.35, 4.85, 4, 0.5)):
        t = 1.7 * k
        c.circle((x, y), 0.11, color="#B91C1C", fill="#FCA5A5", width=0.6)
        for s in (-0.9, 0.9):
            c.circle((x + 0.13 * math.cos(t + s), y + 0.13 * math.sin(t + s)), 0.055, color=GREY, fill="white", width=0.5)
    c.segment((0.5, 1.2), (4.1, 6.2), color=STUFF, width=2.4)
    c.segment((0.5, 6.2), (4.1, 1.2), color=STUFF, width=2.4)
    words(c, 2.3, 0.65, "``nothing but water''")
    glass(c, 7.6, 1.4, 4.4, 5.2, 0.86)
    median = {r["parameter"]: float(r["median"]) for r in rows("E2/tap-rennes-2025/extract/numbers.csv")}
    count = [(name, round(PER * median[name] / mass), charge, color, tex) for name, mass, charge, color, tex in IONS]
    places = spread(sum(n for _, n, *_ in count), 6.05, 1.75, 9.15, 5.55, 9, 0.5)
    np.random.default_rng(2).shuffle(places)
    k = 0
    for j, (_, n, charge, color, tex) in enumerate(count):
        y = 5.9 - 0.62 * j
        for x, v in [*places[k:k + n], (10.75, y)]:
            c.circle((x, v), 0.17, color=color, fill=tint(color, 0.55) if charge > 0 else "white", width=1.2)
            (plus if charge > 0 else minus)(c, x, v, 0.09, INK, 0.9)
        k += n
        words(c, 11.1, y, tex, pos="right")
        words(c, 13.0, y, str(n), pos="left")
    words(c, 7.6, 0.65, "tap water, Rennes 2025")
