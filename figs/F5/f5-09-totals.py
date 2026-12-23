"""F5, Chapter 9, Section 2: the queue that does not exist, where the calcium sits, totals above and below zero, and the charge."""

from _f5_09 import AMOUNTS, BAD, CHARGE, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, TEX, TOTALS, WELL, bottle, box, card, cross, end, nice, page, say, tick, tile, tint, walk

from chb.figlib import FULL, figure


@figure("f5-09-error-one-after-another", size=(FULL, 2.6), kind="drawing",
        alt="Two pictures. Left, with a red cross, the wrong idea: three reactions stand in a queue at a counter and take stones one after the other. Right, with a green tick, what is true: calcium, carbonate, H plus, phosphate and ammonia are joined by lines to the words they are part of, all at once.")
def one_after_another(c):
    page(c, FULL, 2.6)
    card(c, 0.1, 0.1, 5.7, 6.5, color=BAD, width=1.3)
    card(c, 6.0, 0.1, 13.36, 6.5, color=GOOD, width=1.3)
    cross(c, 0.55, 6.05)
    say(c, 0.95, 6.05, "a queue", color=BAD)
    tick(c, 6.45, 6.05)
    say(c, 6.85, 6.05, "all at the same time", color=GOOD)
    for k, (a, b, words) in enumerate(((1, 2, "first"), (0, 4, "then"), (0, 3, "at last"))):
        y = 4.8 - 1.5 * k
        say(c, 0.4, y, words, size=FINE)
        tile(c, 2.35, y, a, w=1.05)
        c.text((3.12, y), STRUT + "$+$")
        tile(c, 3.9, y, b, w=1.05)
        if k < 2:
            c.arrow((3.12, y - 0.5), (3.12, y - 1.0), color=BAD, width=1.5)
    c.text((2.9, 0.6), STRUT + "with what is left", size=FINE, color=BAD)
    stones = {1: (7.0, 1.4), 2: (9.7, 1.4), 0: (9.7, 4.9), 3: (12.4, 1.4), 4: (12.4, 4.9)}
    words = {"CaHCO3+": (7.6, 3.3), "HCO3-": (9.7, 3.15), "HPO4-2": (11.8, 3.15), "NH4+": (11.05, 5.75)}
    parts = {r[0]: r[3] for r in WELL}
    half = {name: 0.88 if name == "CaHCO3+" else 0.72 for name in words}

    def edge(p, q, w, h):
        """The point where the way from p to q leaves the box around p."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        t = min(w / abs(dx) if dx else 9, h / abs(dy) if dy else 9)
        return p[0] + t * dx, p[1] + t * dy
    for name, p in words.items():
        for k, n in enumerate(parts[name]):
            if n:
                c.segment(edge(p, stones[k], half[name], 0.34), edge(stones[k], p, 0.575, 0.36), color="muted", width=1.2)
    for name, (x, y) in words.items():
        w = half[name]
        card(c, x - w, y - 0.34, x + w, y + 0.34, color=CHOSEN, fill="white", width=1.1)
        c.text((x, y), STRUT + nice(TEX[name]), color=CHOSEN)
    for k, (x, y) in stones.items():
        tile(c, x, y, k)
    c.text((9.7, 0.55), STRUT + "each stone is in several words", size=FINE, color=GOOD)


@figure("f5-09-where-is-the-calcium", size=(FULL, 1.8), kind="graph",
        alt="A long bar for 2.0 mmol/L of calcium, divided into four parts: 1.845 free, 0.091 in the pair with hydrogencarbonate, 0.022 with carbonate and 0.042 with hydrogenphosphate. The last three parts are drawn again below, ten times longer.")
def calcium(c):
    page(c, FULL, 1.8)
    parts = [("Ca+2", tint(CHOSEN, 0.7)), ("CaHCO3+", tint(LOST, 0.6)), ("CaCO3", tint(LOST, 0.8)), ("CaHPO4", tint(LOST, 0.35))]
    assert abs(sum(AMOUNTS[n] for n, _ in parts) - 2) < 1e-9
    u, x = 13.2 / 2.0, 0.13
    for name, fill in parts:
        w = AMOUNTS[name] * u
        box(c, x, 3.0, x + w, 3.8, fill, "ink", 0.7)
        if name == "Ca+2":
            c.text((x + w / 2, 3.4), STRUT + "free " + nice("Ca^{2+}") + f", {AMOUNTS[name]:.3f}")
            start = x + w
        x += w
    c.text((6.73, 4.2), STRUT + "2.0 mmol/L of calcium went in")
    far = 6.0 * u * (2 - AMOUNTS["Ca+2"])
    y = 1.1
    a = 13.33 - far
    c.segment((start, 3.0), (a, y + 0.8), color="muted", width=0.8, dash="dashed")
    c.segment((13.33, 3.0), (13.33, y + 0.8), color="muted", width=0.8, dash="dashed")
    say(c, 0.13, 1.72, "with a partner,", color=LOST)
    say(c, 0.13, 1.25, "drawn six times as long", color=LOST)
    for name, fill in parts[1:]:
        w = 6 * AMOUNTS[name] * u
        box(c, a, y, a + w, y + 0.8, fill, "ink", 0.7)
        if w > 1.3:
            c.text((a + w / 2, y + 0.4), STRUT + nice(TEX[name]))
        c.text((a + w / 2, y - 0.3), STRUT + f"{AMOUNTS[name]:.3f}", size=FINE)
        if name == "CaCO3":
            c.text((a + w / 2, y - 0.72), STRUT + nice(TEX[name]), size=FINE)
        a += w


@figure("f5-09-total-of-h", size=(FULL, 2.3), kind="drawing",
        alt="Three bottles with 1 mmol/L of hydrogen chloride, sodium chloride and sodium hydroxide. A scale shows the total of H plus: plus 1 for the acid, 0 for the salt and minus 1 for the base. The amounts of H plus are ten to the minus 3, ten to the minus 7 and ten to the minus 11 mol/L.")
def total_h(c):
    page(c, FULL, 2.3)
    oh = (("OH-", "OH^-", -14.0, (-1,)), ("H+", "H^+", 0.0, (1,)))
    for k, (name, total, fill, colour) in enumerate((("HCl", 1, "#F7E3E0", CHOSEN), ("NaCl", 0, "#EAF1F6", RAW), ("NaOH", -1, "#E5E3F5", LOST))):
        x = 0.75 + 4.55 * k
        lg, _, _ = walk(oh, (total,), start=-7.0)
        assert abs(lg[0] + 7 - 4 * total) < 1e-3
        bottle(c, x + 0.25, 1.4, 1.55, 3.7, fill=fill)
        c.text((x + 0.25, 2.55), STRUT + nice(name))
        zero, v = 3.4, x + 2.05
        c.segment((v - 0.55, zero), (v + 0.85, zero), color="ink", width=0.9)
        say(c, v + 0.92, zero, "0", size=FINE)
        if total:
            box(c, v - 0.25, min(zero, zero + 1.3 * total), v + 0.55, max(zero, zero + 1.3 * total), tint(colour, 0.6), colour, 1.1)
        c.text((v + 0.15, zero + (1.65 if total > 0 else 0.35 if total == 0 else -1.65)), STRUT + ("$+1$" if total > 0 else "$0$" if total == 0 else "$-1$"), color=colour)
        c.text((x + 1.3, 0.85), STRUT + r"$[\mathrm{H^+}] = 10^{%d}$ mol/L" % round(lg[0]))
        c.text((x + 1.3, 0.35), STRUT + "above zero", size=FINE, color=GOOD)
    c.text((7.85, 5.45), STRUT + "bars: total of " + nice("H^+"), size=FINE, color=RAW)
    c.text((7.85, 5.0), STRUT + "in mmol/L", size=FINE, color=RAW)


@figure("f5-09-count-the-unknowns", size=(FULL, 2.3), kind="drawing",
        alt="On the left fifteen empty circles, the unknown amounts. In the middle five totals and ten constants, fifteen equations. An arrow leads to the right, where only five circles are left, one for each stone, and from them fifteen filled circles follow.")
def count(c):
    page(c, FULL, 2.3)
    for x, words in ((1.75, "15 unknowns"), (5.7, "15 equations"), (10.88, "5 are enough")):
        c.text((x, 5.4), STRUT + words, color=CHOSEN)
    for k in range(15):
        c.circle((0.55 + 0.6 * (k % 5), 4.45 - 1.15 * (k // 5)), 0.23, n=40, fill="white", color="ink", width=1.1)
        c.text((0.55 + 0.6 * (k % 5), 4.45 - 1.15 * (k // 5)), "?", size=FINE)
    c.text((1.75, 1.2), STRUT + "how much of each?", size=FINE, color=RAW)
    card(c, 4.0, 3.35, 7.4, 4.8, fill=tint(CHOSEN, 0.9), color=CHOSEN)
    c.text((5.7, 4.35), STRUT + "10 constants")
    c.text((5.7, 3.8), STRUT + "for the other words", size=FINE)
    card(c, 4.0, 1.55, 7.4, 3.0, fill=tint(GOOD, 0.9), color=GOOD)
    c.text((5.7, 2.55), STRUT + "5 totals")
    c.text((5.7, 2.0), STRUT + "one for each stone", size=FINE)
    c.text((3.62, 3.2), STRUT + "$=$", size="Large")
    c.arrow((7.6, 3.2), (8.35, 3.2), color="ink", width=2.0)
    for k in range(5):
        x = 9.02 + 0.93 * k
        tile(c, x, 4.3, k, w=0.88, h=0.66, size=FINE)
        c.text((x, 3.6), "?")
    c.arrow((10.88, 3.3), (10.88, 2.75), color="ink", width=1.6)
    for k in range(15):
        c.circle((9.54 + 0.67 * (k % 5), 2.35 - 0.52 * (k // 5)), 0.17, n=36, fill=tint(CHOSEN, 0.4), color=CHOSEN, width=0.9)
    c.text((10.88, 0.75), STRUT + "all others follow", size=FINE, color=RAW)
    c.text((10.88, 0.3), STRUT + "from the constants", size=FINE, color=RAW)


@figure("f5-09-charge-as-a-check", size=(FULL, 2.3), kind="graph",
        alt="Two pairs of bars. For the whole recipe the plus charges and the minus charges are both 4.4 mmol/L. For the recipe without the ammonium the plus charges end 0.2 mmol/L lower than the minus charges, and the gap is marked.")
def charge(c):
    page(c, FULL, 2.3)
    z = {r[0]: sum(n * q for n, q in zip(r[3], CHARGE, strict=True)) for r in WELL}
    x0, u = 2.35, 1.9
    results = []
    for k, (words, totals) in enumerate((("the recipe", TOTALS), ("ammonium forgotten", (4.5, 2.0, 4.2, 0.1, 1e-12)))):
        _, a, _ = walk(WELL, totals)
        plus, minus = sum(z[n] * v for n, v in a.items() if z[n] > 0), -sum(z[n] * v for n, v in a.items() if z[n] < 0)
        results.append(minus - plus)
        y = 4.35 - 2.25 * k
        say(c, 0.1, y + 0.95, words, color=GOOD if k == 0 else BAD)
        for j, (sign, v, colour) in enumerate((("plus", plus, CHOSEN), ("minus", minus, RAW))):
            v0 = y + 0.2 - 0.68 * j
            say(c, 0.4, v0, sign)
            box(c, x0, v0 - 0.27, x0 + u * v, v0 + 0.27, tint(colour, 0.6), colour)
            say(c, x0 + 0.2, v0, f"{v:.2f} mmol/L")
        if k == 0:
            tick(c, x0 + u * plus + 0.5, y - 0.12)
            say(c, x0 + u * plus + 0.85, y - 0.12, "they meet", color=GOOD)
        else:
            a0, a1 = x0 + u * plus, x0 + u * minus
            box(c, a0, y - 0.07, a1, y + 0.47, "white", BAD, 1.3)
            cross(c, a1 + 0.35, y - 0.12)
            say(c, a1 + 0.7, y - 0.12, "gap 0.2", color=BAD)
    assert abs(results[0]) < 1e-6 and abs(results[1] - 0.2) < 1e-6


@figure("f5-09-check-totals", size=(FULL * 0.9, 1.75), kind="drawing",
        alt="Left a recipe for one litre: 1.5 mmol of calcium two plus, 3 mmol of hydrogencarbonate, 0.5 mmol of carbon dioxide and 1 mmol of sodium hydroxide. Right three totals: calcium 1.5, carbonate 3.5 and H plus 5.0.")
def check_totals(c):
    page(c, FULL * 0.9, 1.75)
    card(c, 0.1, 0.15, 6.0, 4.3)
    say(c, 0.4, 3.85, "in one litre, in mmol", color=RAW)
    for k, (tex, n) in enumerate((("Ca^{2+}", "1.5"), ("HCO_3^-", "3"), ("CO_2", "0.5"), ("NaOH", "1"))):
        end(c, 2.0, 3.1 - 0.72 * k, n)
        say(c, 2.6, 3.1 - 0.72 * k, nice(tex))
    c.arrow((6.2, 2.2), (7.0, 2.2), color="ink", width=1.8)
    card(c, 7.2, 0.15, 12.0, 4.3, color=CHOSEN)
    say(c, 7.5, 3.85, "three totals", color=CHOSEN)
    for k, (s, n) in enumerate(((1, "1.5"), (2, "3.5"), (0, "5.0"))):
        y = 2.95 - 0.95 * k
        tile(c, 8.5, y, s)
        end(c, 10.9, y, n)
