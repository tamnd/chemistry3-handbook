"""I1, Chapter 11, Section 11.4. Four acids that differ by one oxygen, their strength, and the charge that spreads."""

from _i1_11 import FULL, GOLD, HUE, MARK, RED, SMALL, UNDER, el, frame, label, math, molecule, oxoacid, page, text, tint

from chb.figlib import figure

NAMES = ("hypochlorous", "chlorous", "chloric", "perchloric")
FORMULA = (r"\mathrm{HClO}", r"\mathrm{HClO_2}", r"\mathrm{HClO_3}", r"\mathrm{HClO_4}")


@figure("i1-11-four-acids", size=(FULL, 2.7), kind="molecule-3d",
        alt="Four molecules in a row. In each a chlorine atom is in the middle, with one, two, three and four oxygen atoms round it. The hydrogen sits on an oxygen each time. The bare oxygens are "
            "0, 1, 2 and 3. The acids are hypochlorous, chlorous, chloric and perchloric acid.")
def four_acids(c):
    page(c, FULL, 2.7)
    for n in range(4):
        x = 1.75 + 3.3 * n
        atoms, bonds, lone = oxoacid(n)
        molecule(c, atoms, bonds, lone, turn=(20, 28, 28, 28)[n], tilt=16, scale=0.74, at=(x - 0.1, 3.95))
        c.label((x, 1.6), FORMULA[n], pos="center", gap=0, color=HUE["Cl"])
        label(c, x, 1.08, NAMES[n] + " acid", "ink", "center")
        label(c, x, 0.55, f"{n} bare oxygen" + ("" if n == 1 else "s"), GOLD, "center")
    for n in range(3):
        c.arrow((3.0 + 3.3 * n, 6.35), (3.8 + 3.3 * n, 6.35), color=MARK, width=1.1)
        label(c, 3.4 + 3.3 * n, 6.62, "+ O", MARK, "center")


MEASURED = ((0, 10.62, r"\mathrm{HIO}", "I"), (0, 9.23, r"\mathrm{H_3AsO_3}", ""), (0, 8.58, r"\mathrm{HBrO}", "Br"), (0, 7.55, r"\mathrm{HClO}", "Cl"),
            (1, 3.22, r"\mathrm{HNO_2}", ""), (1, 2.25, r"\mathrm{H_3AsO_4}", ""), (1, 2.15, r"\mathrm{H_3PO_4}", ""), (1, 1.98, r"\mathrm{HClO_2}", "Cl"), (1, 1.77, r"\mathrm{H_2SO_3}", ""),
            (2, 0.81, r"\mathrm{HIO_3}", "I"), (2, -2.7, r"\mathrm{HClO_3}", "Cl"), (3, 1.99, r"\mathrm{HSO_4^-}", ""), (3, -10, r"\mathrm{HClO_4}", "Cl"))


@figure("i1-11-strength-over-oxygen", size=(5.03, 3.4), kind="graph",
        alt="The pKa of thirteen acids over the number of bare oxygens, with the line 8 minus 5 n. With none: HIO 10.62, H3AsO3 9.23, HBrO 8.58, HClO 7.55. With one: HNO2 3.22, H3AsO4 2.25, H3PO4 2.15, "
            "HClO2 1.98, H2SO3 1.77. With two: HIO3 0.81, HClO3 about minus 2.7. With three: HClO4 about minus 10, and far above the line the ion hydrogen sulfate, 1.99.")
def strength(c):
    page(c, 5.03, 3.4)
    f = frame(c, (0, 3), (-12, 12), (1.6, 1.0, 10.9, 7.75))
    for v in range(-12, 13, 4):
        c.segment(f(0, v), f(3.15, v), color="muted", width=0.4, dash="dotted", layer=UNDER)
        label(c, 1.4, f(0, v)[1], f"$-${-v}" if v < 0 else str(v), "ink", "left")
    c.segment(f(0, -12), f(3.15, -12), width=0.8)
    c.arrow(f(0, -12), (1.6, 8.15), width=0.8)
    for n in range(4):
        label(c, f(n, 0)[0], 0.68, str(n), "ink", "center")
    label(c, 11.9, 0.2, "number of bare oxygens", "ink", "left")
    c.label((0.55, 8.2), r"\mathrm{p}K_\mathrm{a}", pos="center", gap=0)
    c.segment(f(0, 8), f(3.1, 8 - 15.5), color=MARK, width=1.5)
    c.label(tuple(f(2.5, -3.2)), r"8-5n", pos="right", gap=0, color=MARK)
    label(c, 12.6, 7.0, "weak", "muted", "left")
    label(c, 12.6, 1.6, "strong", "muted", "left")
    c.arrow((12.3, 6.6), (12.3, 2.0), color="muted", width=0.8)
    spots = {0: [11.3, 9.95, 8.6, 7.2], 1: [3.6, 2.2, 0.8, -0.6, -2.0], 2: [0.75, -2.9], 3: [2.6, -10]}
    for n in range(4):
        for (_, v, name, x), h in zip([m for m in MEASURED if m[0] == n], spots[n], strict=True):
            p, col = f(n, v), HUE.get(x, "ink")
            open_ = name in (r"\mathrm{HClO_3}", r"\mathrm{HClO_4}")
            side = -1 if n in (1, 3) or "ClO_3" in name else 1
            q = (p[0] + side * (0.75 if n < 2 else 0.6), f(0, h)[1])
            c.segment((p[0] + side * 0.1, p[1]), (q[0] - side * 0.06, q[1]), color="muted", width=0.5)
            c.circle(tuple(p), 0.1, color=col, fill="white" if open_ else col, width=1.2)
            c.label(q, name, pos="right" if side > 0 else "left", gap=0, color=col, size=SMALL)


@figure("i1-11-charge-spreads", size=(5.03, 2.35), kind="structure",
        alt="Four ions of chlorine with one, two, three and four oxygen atoms. The red shading of each oxygen shows its share of one negative charge: all of it, a half, a third and a quarter.")
def charge_spreads(c):
    page(c, 5.03, 2.35)
    ways = ((90,), (145, 35), (90, 210, 330), (45, 135, 225, 315))
    share = ("1", r"\tfrac12", r"\tfrac13", r"\tfrac14")
    names = (r"\mathrm{ClO^-}", r"\mathrm{ClO_2^-}", r"\mathrm{ClO_3^-}", r"\mathrm{ClO_4^-}")
    for n, w in enumerate(ways):
        x, y = 1.6 + 3.2 * n, 3.55
        for a in w:
            t = math.radians(a)
            p = (x + 1.05 * math.cos(t), y + 1.05 * math.sin(t))
            c.segment((x, y), p, width=1.4)
            c.circle(p, 0.66, color=None, fill=tint(RED, 1 - 0.55 / len(w)))
            c.circle(p, 0.42, color="ink", width=0.7, fill=tint(RED, 1 - 0.8 / len(w)))
            c.label(p, r"\mathrm{O}", pos="center", gap=0, color="white" if n == 0 else "ink")
        el.atom(c, (x, y), "Cl", 0.42)
        c.label((x, 1.15), names[n], pos="center", gap=0, color=HUE["Cl"])
        text(c, x, 0.45, f"${share[n]}$ of the charge" if n else "all of the charge", RED, size=SMALL)
    label(c, 0.1, 5.65, "share of each oxygen", "muted")


def flat(c, x, y, centre, arms, k=1.0):
    """An acid laid flat: arms are (angle, 0 or the turn of the hydrogen in degrees)."""
    for a, h in arms:
        t = math.radians(a)
        p = (x + k * math.cos(t), y + k * math.sin(t))
        c.segment((x, y), p, width=1.4)
        if h:
            u = math.radians(a + h)
            q = (p[0] + 0.72 * k * math.cos(u), p[1] + 0.72 * k * math.sin(u))
            c.segment(p, q, width=1.4)
            el.atom(c, q, "H", 0.22)
        el.atom(c, p, "O", 0.32)
    el.atom(c, (x, y), centre, 0.38)


@figure("i1-11-check-order-acids", size=(4.77, 2.2), kind="structure",
        alt="Four acids laid flat, with the letters A to D. A: sulfur with four oxygens, two of them with hydrogen. B: arsenic with three oxygens, each with hydrogen. C: chlorine with four oxygens, one of "
            "them with hydrogen. D: nitrogen with two oxygens, one of them with hydrogen.")
def order_acids(c):
    page(c, 4.77, 2.2)
    sets = (("A", "S", ((180, 55), (0, 55), (90, 0), (270, 0))), ("B", "As", ((90, -60), (210, -60), (330, -60))), ("C", "Cl", ((180, 55), (0, 0), (90, 0), (270, 0))), ("D", "N", ((205, -60), (335, 0))))
    for i, (n, s, arms) in enumerate(sets):
        x = 1.65 + 3.05 * i - (0.1 if i == 3 else 0)
        flat(c, x, 2.75, s, arms, 0.92)
        text(c, x, 0.55, rf"\textbf{{{n}}}")
