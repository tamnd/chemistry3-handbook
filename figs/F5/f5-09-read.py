"""F5, Chapter 9, Section 4 and the summary: 15 amounts on one axis, three sentences, two phosphates, the acid that drips."""

import math

from _f5_09 import AMOUNTS, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, TEX, TOTALS, WELL, Plot, bound, box, card, end, nice, page, power, say, tile, tint, walk

from chb.figlib import FULL, figure


@figure("f5-09-fifteen-bars", size=(FULL * 0.95, 3.3), kind="graph",
        alt="Fifteen bars on a logarithmic axis from ten to the minus 8 to 10 mmol/L, sorted. The longest are hydrogencarbonate, calcium, carbon dioxide and ammonium. H plus is the third from the end, and the last are phosphate and phosphoric acid.")
def fifteen(c):
    page(c, FULL * 0.95, 3.3)
    order = sorted(AMOUNTS, key=lambda n: -AMOUNTS[n])
    assert order.index("H+") == 12 and 5.9e7 < AMOUNTS[order[0]] / AMOUNTS[order[-1]] < 6.4e7
    p = Plot(c, (1.9, 1.15, 12.5, 8.15), (-8, 1), (0, 15))
    for k in range(-8, 2):
        u, _ = p.at(k, 0)
        c.segment((u, 1.15), (u, 8.15), color="light", width=0.5)
    for i, name in enumerate(order):
        _, y = p.at(0, 14.5 - i)
        u, _ = p.at(math.log10(AMOUNTS[name]), 0)
        colour = LOST if name == "H+" else CHOSEN
        box(c, 1.9, y - 0.16, u, y + 0.16, tint(colour, 0.55), colour, 0.8)
        end(c, 1.75, y, nice(TEX[name]))
        if name == "H+":
            say(c, u + 0.15, y, "the pH is made of this one", size=FINE, color=LOST)
    p.axes(range(-8, 2), (), "amount in mmol/L", "", fx=lambda k: {0: "1", 1: "10"}.get(k, power(k)))


@figure("f5-09-three-sentences", size=(FULL, 2.2), kind="drawing",
        alt="Three speech boxes. The first: it is a little basic, pH 7.6. The second: nearly all carbonate is hydrogencarbonate, 3.9 mmol/L. The third: one calcium in thirteen has a partner. Beside them small pictures: a scale of pH, a bar that is nearly full, and thirteen circles with one in another colour.")
def sentences(c):
    page(c, FULL, 2.2)
    assert round(1 / bound(AMOUNTS)) == 13 and round(AMOUNTS["HCO3-"] / TOTALS[2], 2) == 0.92
    said = ("It is a little basic, pH 7.6.", "Nearly all the carbonate is " + nice("HCO_3^-") + ", 3.9 mmol/L.", "One calcium in thirteen has a partner.")
    for k, words in enumerate(said):
        y = 4.6 - 1.75 * k
        card(c, 0.9, y - 0.55, 8.6, y + 0.55, color=CHOSEN, fill=tint(CHOSEN, 0.94), width=1.2)
        say(c, 1.2, y, words)
        c.circle((0.42, y), 0.29, n=40, fill="white", color=CHOSEN, width=1.1)
        c.text((0.42, y), str(k + 1))
    y = 4.6
    c.segment((9.2, y - 0.1), (13.1, y - 0.1), color="ink", width=1.0)
    for v in range(4, 11):
        u = 9.2 + 3.9 * (v - 4) / 6
        c.segment((u, y - 0.2), (u, y), color="ink", width=0.8)
        c.text((u, y - 0.5), STRUT + str(v), size=FINE)
    u = 9.2 + 3.9 * 3.6 / 6
    c.arrow((u, y + 0.65), (u, y), color=CHOSEN, width=1.8)
    y -= 1.75
    box(c, 9.2, y - 0.25, 13.1, y + 0.25, "white", "ink")
    box(c, 9.2, y - 0.25, 9.2 + 3.9 * AMOUNTS["HCO3-"] / TOTALS[2], y + 0.25, tint(CHOSEN, 0.5), "ink")
    c.text((10.9, y), STRUT + "92 percent", size=FINE)
    y -= 1.75
    for k in range(13):
        c.circle((9.35 + 0.3 * k, y), 0.13, n=30, fill=tint(LOST, 0.2) if k == 12 else "white", color=LOST if k == 12 else "ink", width=1.0)
    c.text((12.95, y - 0.4), STRUT + "in a pair", size=FINE, color=LOST)


@figure("f5-09-phosphate-shares", size=(FULL * 0.95, 2.75), kind="graph",
        alt="Four curves of the share of all phosphate against the pH from 1 to 14. Phosphoric acid falls and crosses H2PO4 minus at pH 2.17. H2PO4 minus crosses HPO4 two minus at pH 7.21. HPO4 two minus crosses phosphate at pH 12.35.")
def shares(c):
    page(c, FULL * 0.95, 2.75)
    p = Plot(c, (1.35, 1.25, 12.5, 5.9), (1, 14), (0, 104))
    p.axes(range(1, 15), (0, 25, 50, 75, 100), "pH", "share in percent", grid=True)
    lg = (21.721, 19.553, 12.346, 0.0)

    def part(ph):
        w = [10 ** (k - n * ph) for k, n in zip(lg, (3, 2, 1, 0), strict=True)]
        return [100 * v / sum(w) for v in w]
    assert abs(part(7)[2] - 38.3) < 0.05 and abs(part(12)[3] - 31.07) < 0.01 and part(13)[3] > 80 > 20 > part(13)[2]
    names = (("H_3PO_4", RAW, "dotted", 1.25, 60), ("H_2PO_4^-", CHOSEN, "solid", 4.7, 90), ("HPO_4^{2-}", GOOD, "dashed", 9.8, 90), ("PO_4^{3-}", LOST, "solid", 13.4, 72))
    for j, (tex, colour, dash, x, y) in enumerate(names):
        p.line([(1 + 13 * k / 260, part(1 + 13 * k / 260)[j]) for k in range(261)], color=colour, dash=dash, width=2.0)
        u, v = p.at(x, y)
        c.text((u, v) if j != 0 else (u + 0.35, v), STRUT + nice(tex), color=colour)
    for x in (lg[0] - lg[1], lg[1] - lg[2], lg[2] - lg[3]):
        q = part(x)
        u, v = p.at(x, max(q))
        c.point((u, v), color="ink", r=2.0)
        c.text((u, v + 0.42), STRUT + f"{x:.2f}", size=FINE)


@figure("f5-09-drip-the-acid", size=(FULL, 2.9), kind="graph",
        alt="Two graphs against the acid added, from 0 to 5 mmol/L. Above, the pH falls slowly from 7.6 to 6 at 3 mmol/L, then fast to 3.4 at 4.5. Below, hydrogencarbonate falls in a straight line from 3.9 to nothing at a bit more than 4, and carbon dioxide rises to 4.2. A line marks 2 mmol/L of acid, where the pH is 6.33.")
def drip(c):
    page(c, FULL, 2.9)
    data = []
    for k in range(101):
        a = 0.05 * k
        x, m, _ = walk(WELL, (TOTALS[0] + a, *TOTALS[1:]))
        data.append((a, -x[0], m["HCO3-"], m["CO2"]))
    at2 = data[40]
    assert abs(at2[1] - 6.332) < 1e-3 and abs(data[80][1] - 4.793) < 1e-3 and abs(data[90][1] - 3.399) < 1e-3
    top = Plot(c, (1.2, 3.85, 9.3, 6.65), (0, 5), (3, 8))
    low = Plot(c, (1.2, 1.2, 9.3, 3.15), (0, 5), (0, 4.6))
    top.axes(range(6), (3, 4, 5, 6, 7, 8), "", "pH", fx=lambda v: "", grid=True)
    low.axes(range(6), (0, 2, 4), "acid added, in mmol/L", "", grid=True)
    top.line([(a, ph) for a, ph, _, _ in data], color=CHOSEN, width=2.2)
    low.line([(a, h) for a, _, h, _ in data], color=GOOD, width=2.0)
    low.line([(a, g) for a, _, _, g in data], color=LOST, width=2.0, dash="dashed")
    u, _ = top.at(2, 0)
    c.segment((u, 1.2), (u, 6.65), color="muted", width=1.0, dash="dotted")
    top.dots([(2, at2[1])], r=2.4, color=CHOSEN)
    low.dots([(2, at2[2])], r=2.4, color=GOOD)
    low.dots([(2, at2[3])], r=2.4, color=LOST)
    x = 9.75
    say(c, x, 6.3, "with 2.0 mmol/L of acid:")
    say(c, x, 5.65, f"pH {at2[1]:.2f}", color=CHOSEN)
    say(c, x, 2.85, nice("HCO_3^-") + f"  {at2[2]:.2f} mmol/L", color=GOOD)
    say(c, x, 2.3, nice("CO_2") + f"  {at2[3]:.2f} mmol/L", color=LOST)
    say(c, x, 1.55, "below: amounts in mmol/L", size=FINE, color=RAW)
    u, v = low.at(0.25, 3.0)
    say(c, u, v, nice("HCO_3^-"), color=GOOD, size=FINE)
    u, v = low.at(0.25, 1.1)
    say(c, u, v, nice("CO_2"), color=LOST, size=FINE)


@figure("f5-09-check-read", size=(FULL * 0.9, 2.1), kind="graph",
        alt="Six open rings on a logarithmic axis from ten to the minus 5 to 10 mmol/L, marked as invented. Hydrogencarbonate stands at 5, calcium at 2, magnesium at 0.5, carbon dioxide at 0.1, carbonate at 0.01 and H plus at 0.00002 mmol/L.")
def check_read(c):
    page(c, FULL * 0.9, 2.1)
    items = (("HCO_3^-", 5), ("Ca^{2+}", 2), ("Mg^{2+}", 0.5), ("CO_2", 0.1), ("CO_3^{2-}", 0.01), ("H^+", 2e-5))
    p = Plot(c, (0.7, 1.2, 11.6, 4.9), (-5, 1), (0, 6.6))
    for k in range(-5, 2):
        for m in range(1, 10):
            x = k + math.log10(m)
            if x <= 1:
                u, _ = p.at(x, 0)
                c.segment((u, 1.2), (u, 4.9), color="light", width=1.0 if m == 1 else 0.35)
    p.axes(range(-5, 2), (), "amount in mmol/L", "", fx=lambda k: {0: "1", 1: "10"}.get(k, power(k)))
    for i, (tex, v) in enumerate(items):
        u, y = p.at(math.log10(v), 5.9 - i)
        c.segment((u, 1.2), (u, y), color="muted", width=0.7, dash="dotted")
        c.point((u, y), color=RAW, r=2.6, hollow=True)
        (say if i == 5 else end)(c, u + (0.25 if i == 5 else -0.25), y, nice(tex))
    say(c, 0.9, 3.6, "invented", color=RAW)


@figure("f5-09-summary-bottle", size=(FULL, 2.0), kind="drawing",
        alt="Five cards in a row with arrows. Name: a word made of two tiles. Count: the total of a stone. Walk: a small ladder. Read: pH 7.6. Doubt: a question mark in the list.")
def summary(c):
    page(c, FULL, 2.0)
    cards = (("name", ["words from", "a few stones"], CHOSEN), ("count", ["what was put in", "is still there"], CHOSEN), ("walk", ["steps in", "logarithms"], CHOSEN), ("read", ["three", "sentences"], GOOD), ("doubt", ["list and", "constants"], LOST))
    for k, (name, words, colour) in enumerate(cards):
        x = 0.1 + 2.72 * k
        card(c, x, 0.2, x + 2.38, 4.9, color=colour, fill=tint(colour, 0.94), width=1.3)
        c.text((x + 1.19, 4.45), STRUT + name, size="large", color=colour)
        c.text((x + 1.19, 1.1), STRUT + words[0], size=FINE)
        c.text((x + 1.19, 0.65), STRUT + words[1], size=FINE)
        if k < 4:
            c.arrow((x + 2.4, 2.75), (x + 2.7, 2.75), color="muted", width=1.5)
    tile(c, 0.72, 2.75, 0, w=0.98, size=FINE)
    tile(c, 1.8, 2.75, 2, w=0.98, size=FINE)
    x = 2.82
    c.text((x + 1.19, 3.1), STRUT + nice(r"Ca^{2+}\ \ 2.0"))
    c.segment((x + 0.4, 2.75), (x + 2.0, 2.75), color="ink", width=0.8)
    c.text((x + 1.19, 2.35), STRUT + "in four places", size=FINE)
    x = 5.54
    for a in (0.8, 1.55):
        c.segment((x + a, 1.6), (x + a, 3.9), color="ink", width=1.6)
    for j in range(5):
        c.segment((x + 0.8, 1.85 + 0.45 * j), (x + 1.55, 1.85 + 0.45 * j), color="ink", width=1.3)
    c.arrow((x + 1.9, 1.9), (x + 1.9, 3.6), color=CHOSEN, width=1.6)
    c.text((8.26 + 1.19, 2.75), STRUT + "pH 7.6", size="large", color=GOOD)
    x = 10.98
    for j in range(3):
        c.segment((x + 0.5, 3.6 - 0.45 * j), (x + 1.9, 3.6 - 0.45 * j), color="ink", width=1.4)
    c.text((x + 1.19, 2.05), STRUT + "?", size="Large", color=LOST)
