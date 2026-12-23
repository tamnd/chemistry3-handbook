"""I1, Chapter 5, Section 2: the order of the potentials, the three steps, the crowd of water and the drop with spikes."""

import math

from _i1_05 import (
    BLUE,
    DOWN,
    FINE,
    FIRST,
    GOLD,
    MARK,
    PULL,
    PUSH,
    SIZE,
    STRUT,
    UP,
    WRONG,
    D,
    M,
    bar,
    blob,
    card,
    cloud,
    cross,
    ion,
    lines,
    near,
    page,
    tick,
    tint,
    water,
)
from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them
P = D.PRINTED
VOLT, HEAT = dict(zip(M, P["volt"], strict=True)), dict(zip(M, P["with water"], strict=True))


@figure("i1-05-order-that-surprises", size=(0.95 * FULL, 2.5), kind="graph",
        alt="Two graphs over lithium, sodium, potassium, rubidium and caesium. Left, the price of the first electron falls all the "
            "way, from 520 to 376 kilojoule per mole. Right, the standard potential is -3.040 volts for lithium, rises to -2.714 "
            "for sodium, and falls again over -2.936 and -2.943 to -3.027 for caesium.")
def order(c):
    page(c, 0.95 * FULL, 2.5)
    for x0, values, low, top, ticks, name, unit, fmt in (
            (1.0, FIRST, 350, 550, range(350, 551, 50), r"\text{1st electron}", r"\mathrm{kJ/mol}", "{:.0f}"),
            (7.6, VOLT, -3.1, -2.6, (-3.1, -3.0, -2.9, -2.8, -2.7, -2.6), r"E^\circ", r"\mathrm{V}", "{:.3f}")):
        f = ph.Frame(c, (0, 5), (low, top), box=(x0, 0.75, x0 + 4.9, 5.3))
        f.axes("", name, "", unit, xticks=[], yticks=list(ticks), yticklabels=[f"{t:.1f}" if top < 0 else str(t) for t in ticks])
        pts = [f(i + 0.5, values[m]) for i, m in enumerate(M)]
        c.path(pts, color="muted", width=1.0)
        for i, (m, p) in enumerate(zip(M, pts, strict=True)):
            c.point(p, r=3.8, color=PUSH if top > 0 else PULL)
            c.label(p, "{" + fmt.format(values[m]) + "}", pos="below" if top < 0 and m in ("Li", "K", "Rb", "Cs") else "above", gap=6,
                    size=FINE, halo=True)
            c.label(f(i + 0.5, low), rf"\mathrm{{{m}}}", pos="below", gap=4, size=FINE)


@figure("i1-05-three-steps-to-an-ion", size=(FULL, 3.2), kind="graph",
        alt="For each of the five metals three arrows in a row. The first, short, goes up: the metal becomes atoms. The second, "
            "longer, goes up: the atom loses its electron. The third goes down past the start: the ion goes into water. Lithium "
            "has 159.4, 526.4 and -964.3 and ends at -278.5. The others end at -240.1, -252.4, -251.2 and -258.3.")
def three_steps(c):
    page(c, FULL, 3.2)
    y0, k, w = 2.45, 4.6 / 700, 2.42
    c.segment((0.75, y0), (13.35, y0), color="muted", width=0.9)
    c.label((0.7, y0), "0", pos="left", gap=2, size=FINE)
    for i, m in enumerate(M):
        a, b, d = P["atom"][i], P["electron"][i], P["into water"][i]
        x = 1.0 + i * w
        top, end = a + b, P["ion in water"][i]
        assert abs(a + b + d - end) < 0.11 and max(abs(u - v) for u, v in zip(D.steps(m), (a, b, d), strict=True)) < 0.06
        y1, y2, y3 = y0 + k * a, y0 + k * top, y0 + k * end
        c.arrow((x + 0.25, y0), (x + 0.25, y1), color=UP, width=2.4)
        c.segment((x + 0.1, y1), (x + 0.95, y1), color="muted", width=0.8)
        c.arrow((x + 0.8, y1), (x + 0.8, y2), color=UP, width=2.4)
        c.segment((x + 0.65, y2), (x + 1.55, y2), color="muted", width=0.8)
        c.arrow((x + 1.4, y2), (x + 1.4, y3), color=DOWN, width=2.4)
        c.segment((x + 1.1, y3), (x + 1.8, y3), width=1.6)
        c.label((x + 0.25, y1), near(a, a, 1), pos="above", gap=4, size=FINE, color=UP, halo=True)
        c.label((x + 0.8, y2), near(b, b, 1), pos="above", gap=4, size=FINE, color=UP, halo=True)
        c.label((x + 1.43, y0 + 0.62 * k * top), "{" + near(d, d, 1) + "}", pos="right", gap=2, size=FINE, color=DOWN, halo=True)
        c.label((x + 1.45, y3), "{" + near(end, end, 1) + "}", pos="below", gap=4, size=FINE)
        el.atom(c, (x + 0.55, 0.72), m, r=0.36, show="symbol", charge=1, size=FINE)
    c.text((0.95, 7.75), "up: metal to atoms, then atom to ion", pos="right", gap=0, size=FINE, color=UP)
    c.text((8.1, 7.75), "down: into the water", pos="right", gap=0, size=FINE, color=DOWN)
    c.text((0.05, 0.05), STRUT, pos="right", size=FINE)


@figure("i1-05-small-ion-many-waters", size=(0.95 * FULL, 2.75), kind="particles",
        alt="Two ions among water molecules at one scale. Left, a small lithium ion with four water molecules close around it. Right, "
            "a large caesium ion with six water molecules further out, with gaps, and two of them turning away. The oxygen atoms "
            "point to the ion, the hydrogen atoms away.")
def crowd(c):
    page(c, 0.95 * FULL, 2.75)
    k = 0.66 / 100                                                             # cm for one picometre
    y, r = 3.95, k * 137
    for x, m, n, gap, off in ((3.0, "Li", 4, 0.0, 45), (9.1, "Cs", 6, 0.12, 0)):
        d = k * SIZE[m] + r + gap
        for i in range(n):
            a = off + 360 * i / n
            out = d + (0.22 if m == "Cs" and i in (1, 4) else 0)
            t = math.radians(a + (9 if m == "Cs" and i in (1, 4) else 0))
            water(c, x + out * math.cos(t), y + out * math.sin(t), a + 180 + (34 if m == "Cs" and i in (1, 4) else 0), r=0.62 * r)
        ion(c, x, y, m, k * SIZE[m], size=FINE)
        c.text((x, 0.3), "lithium ion, 68 pm: tight" if m == "Li" else "caesium ion, 177 pm: loose", size=FINE)


@figure("i1-05-small-ion-drags", size=(0.95 * FULL, 2.7), kind="drawing",
        alt="Four pale balls, each with a darker ball inside. The pale ones are as large as the ion seems to be when it moves through "
            "water: 337 picometres for lithium, 244 for sodium, 190 for rubidium and 170 for caesium. The bare ions inside grow from "
            "68 to 177. Under them the speeds of spreading grow from 1.0 to 1.9.")
def drags(c):
    page(c, 0.95 * FULL, 2.7)
    k, y = 1.6 / 337, 4.25
    for x, m, big, d in ((1.75, "Li", 337, "1.0"), (5.05, "Na", 244, "1.35"), (8.1, "Rb", 190, "1.7"), (11.0, "Cs", 170, "1.9")):
        if big > SIZE[m]:
            c.circle((x, y), k * big, fill=tint(PULL, 0.75), color=PULL, width=1.0)
            el.atom(c, (x, y), m, r=k * SIZE[m], show="symbol", charge=1, size=FINE)
        else:
            el.atom(c, (x, y), m, r=k * SIZE[m], show="symbol", charge=1, size=FINE)
            c.circle((x, y), k * big, color=PULL, width=1.4, dash="dashed")
        c.label((x, 2.25), rf"{big}\ \mathrm{{pm}}", pos="center", size=FINE, color=PULL)
        c.label((x, 1.55), rf"({SIZE[m]}\ \mathrm{{pm}})", pos="center", size=FINE)
        n = float(d)
        c.arrow((x - 0.55 * n, 0.9), (x + 0.55 * n, 0.9), color=MARK, width=2.2)
        c.label((x, 0.4), d, pos="center", size=FINE, color=MARK)
    c.text((0.05, 6.5), "blue: the ball that would move like this, with the bare ion inside", pos="right", gap=0, size=FINE)
    c.text((3.75, 5.95), "arrow: how fast it spreads", pos="right", gap=0, size=FINE)


@figure("i1-05-heat-against-haste", size=(FULL, 2.55), kind="graph",
        alt="Five bars for the heat of one mole of metal with water: lithium 223, sodium 184, potassium 197, rubidium 195 and caesium 202 "
            "kilojoule. Beside the bars stand words: lithium fizzes calmly, sodium melts to a ball, potassium catches fire, "
            "rubidium and caesium are violent. An arrow beside the words points down to faster.")
def haste(c):
    page(c, FULL, 2.55)
    k = 6.0 / 230
    c.text((1.0, 6.05), "heat of one mole, kJ", pos="right", gap=0, size=FINE, color=PUSH)
    c.text((9.0, 6.05), "on water", pos="right", gap=0, size=FINE, color=MARK)
    words = ("fizzes calmly", "melts to a ball", "catches fire", "violent", "violent")
    for i, m in enumerate(M):
        y = 5.0 - 1.05 * i
        c.label((0.75, y + 0.35), rf"\mathrm{{{m}}}", pos="left", gap=0)
        bar(c, 1.0, y, 1.0 - k * HEAT[m], y + 0.7, PUSH, 1.0 if m == "Li" else 0.45)
        c.label((1.0 - k * HEAT[m], y + 0.35), str(int(0.5 - HEAT[m])), pos="right", gap=4, size=FINE, color=PUSH)
        c.text((9.0, y + 0.35), words[i], pos="right", gap=0, size=FINE)
    c.arrow((12.4, 5.6), (12.4, 0.9), color=MARK, width=2.4)
    c.text((12.4, 5.75), "slow", pos="above", gap=0, size=FINE, color=MARK)
    c.text((12.4, 0.75), "fast", pos="below", gap=0, size=FINE, color=MARK)


@figure("i1-05-misconception-more-active-more-heat", size=(0.95 * FULL, 2.35), kind="graph",
        alt="Two graphs with five bars. Left, marked as wrong with a cross: the bars grow from lithium to caesium. Right, marked with "
            "a tick: the bars are 223, 184, 197, 195 and 202, and lithium has the highest.")
def misconception(c):
    page(c, 0.95 * FULL, 2.35)
    for x0, values, good in ((0.3, (70, 105, 140, 175, 215), False), (6.9, [-HEAT[m] for m in M], True)):
        w, y0, k = 1.02, 0.8, 3.6 / 230
        c.segment((x0, y0), (x0 + 5.4, y0), width=1.0)
        for i, (m, v) in enumerate(zip(M, values, strict=True)):
            x = x0 + 0.25 + i * w
            bar(c, x, y0, x + 0.72, y0 + k * v, PUSH if good else "#9CA3AF", 0.8 if good else 0.45)
            c.label((x + 0.36, y0), rf"\mathrm{{{m}}}", pos="below", gap=4, size=FINE)
            if good:
                c.label((x + 0.36, y0 + k * v), str(int(v + 0.5)), pos="above", gap=3, size=FINE)
        c.text((x0 + 0.75, 5.5), "heat of one mole, measured" if good else "heat, as many would draw it", pos="right", gap=0, size=FINE)
        (tick if good else cross)(c, x0 + 0.35, 5.5)


@figure("i1-05-fast-spikes-of-metal", size=(FULL, 2.6), kind="story",
        alt="Three pictures of a round drop of metal in water. First the drop is smooth. Then blue clouds, the electrons, leave it "
            "into the water, and plus signs stay in its skin. Last, the drop has long spikes, and around them the water is dark blue. "
            "An arrow under the pictures says: less than a thousandth of a second.")
def spikes(c):
    page(c, FULL, 2.6)
    w = 4.3
    for i, words in enumerate(("a smooth drop", "the electrons leave", "the ions repel each other")):
        x = 0.1 + i * (w + 0.18)
        c.rounded_rect(x, 1.55, x + w, 6.5, 0.14, fill="#E3F0FA", color="muted", width=0.8)
        cx, cy = x + w / 2, 4.05
        if i == 2:
            for q, s in ((1.0, 0.16), (0.85, 0.3)):
                c.path(blob(cx, cy, 1.24 * q + 0.24, 9, 0.34), closed=True, fill=tint(BLUE, s), color="none", width=0)
        c.path(blob(cx, cy, 1.05, 9 if i == 2 else 0, 0.82), closed=True, fill="#C9CDD3", width=1.2)
        if i == 0:
            c.arc((cx, cy), 0.8, 110, 160, color="white", width=2.2)
        if i == 1:
            for j in range(10):
                a = 2 * math.pi * j / 10
                c.label((cx + 0.82 * math.cos(a), cy + 0.82 * math.sin(a)), "+", pos="center", size=FINE, color=WRONG)
                if j % 2 == 0:
                    c.arrow((cx + 1.1 * math.cos(a), cy + 1.1 * math.sin(a)), (cx + 1.38 * math.cos(a), cy + 1.38 * math.sin(a)), width=1.0)
                    cloud(c, cx + 1.7 * math.cos(a), cy + 1.7 * math.sin(a), 0.29, words=False)
        if i == 2:
            for j in range(6):
                a = 2 * math.pi * j / 6
                c.label((cx + 0.6 * math.cos(a), cy + 0.6 * math.sin(a)), "+", pos="center", size=FINE, color=WRONG)
        c.text((cx, 1.15), words, size=FINE)
    c.arrow((0.6, 0.6), (12.9, 0.6), color=MARK, width=1.6)
    c.text((6.75, 0.6), "less than a thousandth of a second", pos="below", gap=3, size=FINE, color=MARK)


@figure("i1-05-check-deep-or-fast", size=(0.95 * FULL, 2.35), kind="drawing",
        alt="Six numbered cards. 1: Lithium gives 223 kilojoule for a mole. 2: In a moment the water takes the electrons. 3: The potential of "
            "sodium is -2.71 volts. 4: Spikes after 0.4 thousandths of a second. 5: The ion is held tightly by its water. 6: A molten "
            "metal keeps a fresh surface.")
def deep_or_fast(c):
    page(c, 0.95 * FULL, 2.35)
    rows = (("Lithium gives", "$223\\ \\mathrm{kJ}$ for a mole."), ("In a moment the water", "takes the electrons."),
            ("The potential of", "sodium is $-2.71\\ \\mathrm{V}$."), ("Spikes after $0.4$", "thousandths of a second."),
            ("The ion is held", "tightly by its water."), ("A molten metal keeps", "a fresh surface."))
    w, h = 4.05, 2.75
    for i, words in enumerate(rows):
        x, y = 0.08 + (i % 3) * (w + 0.18), 3.1 - (i // 3) * (h + 0.2)
        card(c, x, y, x + w, y + h - 0.1)
        c.circle((x + 0.45, y + h - 0.6), 0.29, fill=tint(GOLD, 0.6), width=0.8)
        c.label((x + 0.45, y + h - 0.6), str(i + 1), pos="center", size=FINE)
        lines(c, x + 0.2, y + 1.25, words, 0.55)
