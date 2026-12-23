"""I1, Chapter 6, Section 5: beryllium beside two of its family, four and six water molecules around an ion, and the dust in four steps."""

from _i1_06 import CATION, FULL, HYD, MARK, NARROW, OXY, PUSH, STRUT, ball, card, math, np, page, tint, words

from chb.figlib import figure

ROWS = ((("water around", "the ion"), "4", "6", "8, probably"),
        (("oxide", ""), "acids and strong bases", "acids", "acids"),
        (("chloride", ""), "chains, shared electrons", "ions", "ions"),
        (("salt in water", ""), "acidic", "hardly", "hardly"),
        (("electrons given", ""), "2", "2", "2"))


@figure("i1-06-beryllium-stands-apart", size=(FULL, 2.7), kind="drawing",
        alt="A table with five rows for beryllium, magnesium and calcium. Water molecules around the ion: 4, 6, probably 8. The oxide reacts with acids and strong bases, with acids, with "
            "acids. The chloride: chains with shared electrons, ions, ions. The solution of a salt is acidic: yes, hardly, hardly. Electrons given: 2, 2, 2.")
def apart(c):
    page(c, FULL, 2.7)
    x = (3.0, 7.35, 10.35)
    ends = (7.2, 10.2, 13.2)
    for a, b, m in zip(x, ends, ("Be", "Mg", "Ca"), strict=True):
        ball(c, (a + b) / 2, 6.2, 0.36, m, CATION[m], size="")
    for i, (name, *cells) in enumerate(ROWS):
        y = 5.1 - 1.0 * i
        lines = [w for w in name if w]
        words(c, 0.2, y + (0.21 if len(lines) == 2 else 0), lines)
        for j, (a, b, w) in enumerate(zip(x, ends, cells, strict=True)):
            same = i == 4
            fill = tint(MARK, 0.8) if same else (tint(CATION["Be"], 0.55) if j == 0 else "#F3F4F5")
            card(c, a, y - 0.4, b, y + 0.4, fill=fill, color="muted", width=0.7)
            c.text(((a + b) / 2, y), STRUT + w, size="footnotesize")
    c.text((0.2, 0.3), STRUT + "orange: beryllium does something else. Green: one row is the same for all.", pos="right", gap=0, size="footnotesize", color="muted")


def crowd(c, x, y, k, m, r, places, d):
    """An ion of radius r with water molecules at the distance d in pm. k is cm for one pm, places are directions in space."""
    turn, tilt = math.radians(24), math.radians(16)
    parts = [(0.0, "ion", (0, 0, 0), None)]
    for u in places:
        u = np.array(u, float) / np.linalg.norm(u)
        px, pz = u[0] * math.cos(turn) + u[2] * math.sin(turn), -u[0] * math.sin(turn) + u[2] * math.cos(turn)
        py, pz = u[1] * math.cos(tilt) - pz * math.sin(tilt), u[1] * math.sin(tilt) + pz * math.cos(tilt)
        parts.append((pz, "water", (px, py, pz), None))
    for z, what, u, _ in sorted(parts, key=lambda t: t[0]):
        if what == "ion":
            c.circle((x, y), k * r, n=60, fill=tint(CATION[m], 0.1), width=1.0)
            continue
        cx, cy = x + k * d * u[0], y + k * d * u[1]
        flat = math.hypot(u[0], u[1]) or 1
        out, side = (u[0] / flat, u[1] / flat), (-u[1] / flat, u[0] / flat)
        hs = [(cx + k * (58 * flat * out[0] + s * 76 * side[0]), cy + k * (58 * flat * out[1] + s * 76 * side[1])) for s in (-1, 1)]
        behind = z < 0
        for h in hs if behind else ():
            c.circle(h, k * 55, n=40, fill=HYD, color="muted", width=0.8)
        c.circle((cx, cy), k * 100, n=60, fill=tint(OXY, 0.55 if behind else 0.25), color="muted" if behind else "ink", width=0.9)
        for h in () if behind else hs:
            c.circle(h, k * 55, n=40, fill=HYD, color="ink", width=0.8)


FOUR = ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1))
SIX = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))


@figure("i1-06-four-around-beryllium", size=(FULL, 2.75), kind="molecule-3d",
        alt="Two ions to one scale. Left, a tiny beryllium ion with four water molecules at the corners of a tetrahedron, with 165 pm to the oxygen. Right, a larger magnesium ion with six "
            "water molecules above, below and on four sides, with 211 pm to the oxygen.")
def four(c):
    page(c, FULL, 2.75)
    k = 0.0088
    for x, m, r, places, d, name in ((3.2, "Be", 28, FOUR, 165, "four, at the corners of a tetrahedron"), (10.2, "Mg", 74, SIX, 211, "six, on six sides")):
        crowd(c, x, 4.0, k, m, r, places, d)
        c.text((x, 0.28), STRUT + name, size="footnotesize")
    y = 0.78
    for x, d in ((3.2, 165), (10.2, 211)):
        c.arrow((x - 2.5, y), (x - 2.5 + k * d, y), both=True, width=0.9)
        c.text((x - 2.35 + k * d, y), STRUT + f"{d} pm to the oxygen", pos="right", gap=0, size="footnotesize")
    for m, p, q in (("Be", (3.2, 6.3), (3.2, 4.15)), ("Mg", (8.6, 6.0), (9.85, 4.25))):
        c.segment((p[0] + (0.2 if m == "Mg" else 0), p[1] - 0.25), q, width=0.8)
        c.label(p, rf"\mathrm{{{m}^{{2+}}}}", pos="center")
    c.text((6.0, 6.3), STRUT + "one scale", size="footnotesize", color="muted")


@figure("i1-06-beryllium-and-lungs", size=(FULL, 1.95), kind="story",
        alt="Four cards on a line of time. 1930s, Germany and Russia: workers who refine beryllium fall ill. By 1946, United States: a cluster among makers of fluorescent lamps. 1949: the lamp "
            "makers stop using it. About 1950: limits for the air at work.")
def dust(c):
    page(c, FULL, 1.95)
    c.arrow((0.2, 3.2), (13.4, 3.2), width=2.2, color="muted")
    for i, (when, lines, colour) in enumerate((("1930s", ("Germany, Russia:", "workers who refine", "beryllium fall ill", "in the lungs"), PUSH),
                                               ("by 1946", ("United States:", "a cluster, people", "who make lamps", "with the powder"), PUSH),
                                               ("1949", ("the lamp makers", "stop using it"), MARK), ("about 1950", ("limits for the", "air at work"), MARK))):
        x = 0.25 + 3.32 * i
        card(c, x, 0.3, x + 3.1, 2.45, fill=tint(colour, 0.93), color=colour, width=0.9)
        words(c, x + 0.18, 2.0, lines)
        c.segment((x + 1.55, 2.45), (x + 1.55, 3.2), color=colour, width=1.1)
        c.circle((x + 1.55, 3.2), 0.15, n=36, fill=colour, width=0.8)
        c.text((x + 1.55, 3.75), STRUT + when)
    c.text((3.4, 4.45), STRUT + "what people saw", size="footnotesize", color=PUSH)
    c.text((10.05, 4.45), STRUT + "what they did", size="footnotesize", color=MARK)


@figure("i1-06-check-odd-one", size=(NARROW, 2.0), kind="drawing",
        alt="Five cards. 1: four water molecules stand around the ion. 2: the ion has two plus charges. 3: the oxide reacts with acids and with strong bases. 4: the chloride is made of chains "
            "with shared electrons. 5: the carbonate falls apart when it is hot.")
def odd(c):
    page(c, NARROW, 2.0)
    for i, w in enumerate(("Four water molecules stand around the ion.", "The ion has two plus charges.", "The oxide reacts with acids and with strong bases.",
                           "The chloride is made of chains with shared electrons.", "The carbonate falls apart when it is hot.")):
        y = 4.55 - 0.98 * i
        card(c, 0.2, y - 0.4, 12.0, y + 0.4, fill="#FAF7EE")
        c.circle((0.75, y), 0.27, n=40, fill="white", width=0.9)
        c.label((0.75, y), str(i + 1), pos="center", size="footnotesize")
        c.text((1.3, y), STRUT + w, pos="right", gap=0)
