"""F5, Chapter 9, Section 1 and the opening: the bottle with its 15 names, the three views, and the table of building stones."""



import numpy as np
from _f5_09 import AMOUNTS, CHARGE, CHOSEN, FINE, GOOD, LOST, RAW, SHADES, SHORT, STRUT, TEX, TOTALS, WELL, amount, bottle, box, card, cross, end, nice, page, say, table, tile, tint, walk

from chb.figlib import FILL, FULL, figure
from chb.figlib import particles as ch


def plain_step():
    """One step from 1e-7 for all five stones in plain amounts. Gives {name: mmol/L} after it."""
    a = np.array([r[3] for r in WELL], float)
    k = np.array([r[2] for r in WELL])
    m = np.full(5, 1e-7)
    c = 10 ** (k + a @ np.log10(m))
    slope = (a.T * c) @ a / m                                  # d(count of j) / d(amount of stone k)
    m = m + np.linalg.solve(slope, np.array(TOTALS) / 1000 - a.T @ c)
    signs = np.prod(np.sign(m) ** a, axis=1)
    return {r[0]: 1000 * float(s * 10 ** (r[2] + np.dot(r[3], np.log10(np.abs(m))))) for r, s in zip(WELL, signs, strict=True)}, m


@figure("f5-09-opening-well", size=(FULL, 3.3), kind="drawing",
        alt="A bottle of clear water with a label: well water. Beside it 15 species in two columns of numbers in mmol/L. The blue column, the answer of the program, has only amounts above zero, from 3.86 for hydrogencarbonate down to six times ten to the minus eight for phosphoric acid. "
            "The other column, after one plain step, has amounts below zero for some of the phosphates, and each of these has a cross.")
def opening(c):
    page(c, FULL, 3.3)
    wrong, m = plain_step()
    assert abs(m[3] + 9.03e-9) < 5e-12 and abs(m[0] - 1.04e-7) < 5e-10 and abs(m[1] - 1.52e-4) < 5e-7
    bottle(c, 1.75, 0.75, 2.9, 6.6)
    card(c, 0.65, 2.2, 2.85, 3.9, fill="white")
    c.text((1.75, 3.35), STRUT + "well water")
    c.text((1.75, 2.75), STRUT + "invented", size=FINE, color=RAW)
    c.text((1.75, 0.35), STRUT + "15 kinds of particles", size=FINE)
    x1, x2, x3 = 4.6, 8.55, 12.45
    say(c, x1, 7.95, "in mmol/L", size=FINE, color=RAW)
    end(c, x2, 7.95, "the program", color=CHOSEN)
    end(c, x3, 7.95, "one change, one step", color=LOST)
    c.segment((x1 - 0.1, 7.65), (13.3, 7.65), color="ink", width=0.9)
    order = sorted(AMOUNTS, key=lambda n: -AMOUNTS[n])
    below = [n for n in order if wrong[n] < 0]
    assert set(below) >= {"PO4-3", "HPO4-2", "H2PO4-", "H3PO4", "CaHPO4"} and all(v > 0 for v in AMOUNTS.values())
    for k, name in enumerate(order):
        y = 7.35 - 0.47 * k
        if name in below:
            box(c, x1 - 0.1, y - 0.225, 13.3, y + 0.225, tint(LOST, 0.86))
        say(c, x1, y, nice(TEX[name]))
        end(c, x2, y, amount(AMOUNTS[name]), color=CHOSEN)
        v = wrong[name]
        words = ("$-$" if v < 0 else "") + amount(abs(v))
        end(c, x3, y, words, color=LOST if v < 0 else "ink")
        if v < 0:
            cross(c, 12.95, y, r=0.12, color=LOST)
    end(c, 13.3, 0.27, "below zero", size=FINE, color=LOST)


@figure("f5-09-three-views-bottle", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of the same water. What you see: a glass of clear, colourless liquid. What the particles do: one calcium ion stands by itself, another one stands beside a hydrogencarbonate ion, and there are a carbon dioxide molecule and an ammonium ion. "
            "What the symbols say: three words made from tiles, H and carbonate, two H and carbonate, and H and ammonia.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.polygon([(2.9, 1.6), (7.1, 1.6), (7.1, 5.9), (2.9, 5.9)], fill="#E6F1FA", color=None, layer=FILL)
    see.segment((2.9, 5.9), (7.1, 5.9), color="muted", width=0.8)
    see.path([(2.9, 7.4), (2.9, 1.6), (7.1, 1.6), (7.1, 7.4)], color="ink", width=1.5)
    see.text((5, 0.75), STRUT + "clear and colourless", size=FINE)
    hco3 = {"HCO3-": [("C", 0, 0), ("O", 0.0, 0.78), ("O", -0.675, -0.39), ("O", 0.675, -0.39), ("H", 1.25, -0.02)]}
    ch.molecule(do, (1.6, 7.3), "Ca^2+", r=0.7)
    ch.molecule(do, (2.0, 2.2), "Ca^2+", r=0.7)
    ch.molecule(do, (3.75, 2.75), "HCO3-", r=0.62, shapes=hco3, turn=20)
    ch.molecule(do, (7.3, 7.35), "HCO3-", r=0.62, shapes=hco3, turn=-30)
    ch.molecule(do, (4.6, 5.2), "CO2", r=0.62, turn=35)
    ch.molecule(do, (7.9, 3.4), "NH4+", r=0.62, turn=20)
    do.circle((2.85, 2.5), 1.95, color=CHOSEN, width=1.0, dash="dashed")
    do.text((6.2, 1.35), STRUT + "a pair", size=FINE, color=CHOSEN)
    do.text((5, 0.55), STRUT + "water is not drawn", size=FINE, color=RAW)
    for y, name, stones in ((7.4, "HCO3-", (0, 2)), (5.6, "CO2", (0, 0, 2)), (3.8, "NH4+", (0, 4)), (2.0, "CaHCO3+", (1, 0, 2))):
        symbols.text((0.4, y), STRUT + nice(TEX[name]), pos="right", gap=0, size=FINE)
        for k, s in enumerate(stones):
            tile(symbols, 4.35 + 2.15 * k, y, s, w=1.95, h=1.25, size=FINE)
    symbols.text((5, 0.55), STRUT + "words from a few letters", size=FINE, color=RAW)


@figure("f5-09-letters-and-words", size=(FULL, 2.55), kind="drawing",
        alt="At the top five tiles, the building stones: H plus, Ca two plus, carbonate, phosphate and ammonia. Below them ten words made from these tiles, for example hydrogencarbonate from one H plus and one carbonate, and phosphoric acid from three H plus and one phosphate. Hydroxide is H plus taken away.")
def letters(c):
    page(c, FULL, 2.55)
    say(c, 0.1, 5.85, "five letters", color=CHOSEN)
    for k in range(5):
        tile(c, 3.4 + 1.5 * k, 5.85, k)
    c.segment((0.1, 5.25), (13.36, 5.25), color="muted", width=0.7)
    say(c, 0.1, 4.8, "and ten more words", color=CHOSEN)
    w = 0.92
    for k, (name, _, _, counts) in enumerate(WELL[5:]):
        x, y = (0.1 if k < 5 else 6.9), 4.1 - 0.85 * (k % 5)
        say(c, x, y, nice(TEX[name]))
        c.text((x + 1.75, y), STRUT + "=")
        u = x + 2.6
        for s, n in enumerate(counts):
            for _ in range(abs(n)):
                tile(c, u, y, s, w=w, h=0.64, minus=n < 0, size=FINE)
                u += w + 0.1
        if min(counts) < 0:
            say(c, u - 0.35, y, "taken away from water", size=FINE, color=LOST)


@figure("f5-09-minus-one-h", size=(FULL, 1.75), kind="drawing",
        alt="A water molecule minus one H plus gives a hydroxide ion. Under it a row of the table: OH minus has minus 1 in the column of H plus, and nothing in the others.")
def minus_one(c):
    page(c, FULL, 1.75)
    y = 3.35
    ch.molecule(c, (1.9, y + 0.1), "H2O", r=0.55)
    c.text((1.9, y - 0.85), STRUT + "water, not counted", size=FINE, color=RAW)
    c.text((4.05, y), STRUT + r"$-$", size="Large", color=LOST)
    ch.molecule(c, (5.6, y), "H+", r=0.62, show="symbol")
    c.text((5.6, y - 0.85), STRUT + "taken away", size=FINE, color=LOST)
    c.text((7.4, y), STRUT + "$=$", size="Large")
    ch.molecule(c, (9.3, y), "OH-", r=0.55)
    c.text((9.6, y - 0.85), STRUT + r"the ion " + nice("OH^-"), size=FINE)
    table(c, 0.6, 1.72, [2.6, 1.9, 1.9, 1.9, 1.9, 1.9], [["", *(nice(s) for s in SHORT)], [nice("OH^-"), "$-1$", "", "", "", ""]], step=0.68, inks={(1, 1): LOST})


@figure("f5-09-table-of-the-bottle", size=(FULL, 3.5), kind="drawing",
        alt="A table with fifteen rows, one for each species, and five columns, one for each stone, and a last column with the logarithm of the constant. The first five rows are the stones themselves with a single 1. Then come OH minus with minus 1 and minus 14.000, hydrogencarbonate with 1 and 1 and 10.329, "
            "carbon dioxide with 2 and 1 and 16.681, the phosphates with one, two or three H plus, ammonium, and three pairs with calcium.")
def big_table(c):
    page(c, FULL, 3.5)
    rows = [["species", *(nice(s) for s in SHORT), r"$\lg K$"]]
    for name, tex, lgk, counts in WELL:
        rows.append([nice(tex), *(("" if n == 0 else f"${n}$") for n in counts), "0" if name in ("H+", "Ca+2", "CO3-2", "PO4-3", "NH3") else f"${lgk:.3f}$"])
        assert sum(a * z for a, z in zip(counts, CHARGE, strict=True)) == {"-": -1, "+": 1}.get(name[-1], 0 if name[-2] not in "+-" else int(name[-2] + name[-1]))
    step, top = 0.515, 8.7
    widths = [2.6, 1.6, 1.6, 1.6, 1.6, 1.6, 2.5]
    x = 0.18
    for k in range(5):
        u = x + widths[0] + 1.6 * k
        box(c, u, top - 16 * step, u + 1.6, top, tint(SHADES[k], 0.35))
    table(c, x, top, widths, rows, step=step, inks={(6, 1): LOST} | {(r, 6): CHOSEN for r in range(6, 16)})
    c.segment((x, top - 6 * step), (x + sum(widths), top - 6 * step), color="muted", width=0.6)
    c.text((x + 2.6 + 4.0, 0.2), STRUT + "how often each stone is in it", size=FINE, color=RAW)


CARBON = (("H+", "H^+", 1), ("OH-", "OH^-", -1), ("CO3-2", "CO_3^{2-}", -2), ("HCO3-", "HCO_3^-", -1), ("CO2", "CO_2", 0))


def carbon(second, k):
    """The rows of the bottle with carbonates, with H+ and a second stone."""
    k1, k2 = 10.329, 16.681 - 10.329
    n = {"CO3-2": 0, "HCO3-": 1, "CO2": 2}
    lg = {0: 0.0, 1: k1, 2: k1 + k2}
    base = n[second]
    return [(name, tex, 0.0 if name == "H+" else -14.0 if name == "OH-" else lg[n[name]] - lg[base], (1, 0) if name == "H+" else (-1, 0) if name == "OH-" else (n[name] - base, 1)) for name, tex, _ in CARBON]


@figure("f5-09-choose-the-stones", size=(FULL, 2.7), kind="drawing",
        alt="Two tables for one bottle. On the left the stones are H plus and carbonate, on the right H plus and hydrogencarbonate. The numbers in the rows and the constants differ. Below stand the five amounts in mmol/L, and they are the same for both.")
def choose(c):
    page(c, FULL, 2.7)
    put = {"HCO3-": 2.0, "CO2": 0.5}
    answers = []
    for k, (second, tex, x) in enumerate((("CO3-2", "CO_3^{2-}", 0.1), ("HCO3-", "HCO_3^-", 7.0))):
        rows = carbon(second, k)
        parts = {r[0]: r[3] for r in rows}
        totals = [sum(v * parts[n][j] for n, v in put.items()) for j in range(2)]
        _, amounts, _ = walk(rows, totals)
        answers.append(amounts)
        say(c, x + 0.05, 6.5, "stones " + nice("H^+") + " and " + nice(tex), color=CHOSEN)
        cells = [["", nice("H^+"), nice(tex), r"$\lg K$"]] + [[nice(t), *(f"${n}$" if n else "" for n in a), f"${lg:.3f}$" if lg else "0"] for _, t, lg, a in rows]
        cells.append(["in all", *(f"${t:.1f}$" for t in totals), ""])
        bottom = table(c, x, 6.15, [1.6, 1.3, 1.5, 1.95], cells, step=0.53)
        c.segment((x, bottom + 0.53), (x + 6.35, bottom + 0.53), color="muted", width=0.6)
    assert all(abs(answers[0][n] / answers[1][n] - 1) < 1e-8 for n in answers[0])
    card(c, 0.1, 0.12, 13.35, 1.95, color=GOOD, fill=tint(GOOD, 0.94))
    say(c, 0.35, 1.6, "the same water, in mmol/L", size=FINE, color=GOOD)
    for k, (name, tex, _) in enumerate(CARBON):
        x = 1.5 + 2.6 * k
        c.text((x, 1.1), STRUT + nice(tex))
        c.text((x, 0.55), STRUT + amount(answers[0][name]))


@figure("f5-09-check-stones", size=(FULL * 0.8, 1.05), kind="drawing",
        alt="A table with the five stones as columns and two rows. The row of H2PO4 minus has 2 in the column of H plus and 1 in the column of phosphate. The row of HPO4 two minus has five empty boxes with question marks.")
def check_stones(c):
    page(c, FULL * 0.8, 1.05)
    w = 1.62
    table(c, 0.1, 2.5, [2.3, w, w, w, w, w], [["", *(nice(s) for s in SHORT)], [nice("H_2PO_4^-"), "2", "", "", "1", ""], [nice("HPO_4^{2-}"), *["?"] * 5]], step=0.76, inks={(2, k): CHOSEN for k in range(1, 6)})
