"""I1, Chapter 4, the problems: five partners, a cell of LiH, an advertisement, and two loads of hydrogen."""

from _i1_04 import FULL, HYDRIDE, HYDRO, PULL, STRUT, bond, card, el, math, np, page, tint, words

from chb.figlib import figure, ptable

PARTNERS = {"K": "A", "Be": "B", "Pd": "C", "Si": "D", "S": "E"}
EDGE, SMALL = 408.3, 68.3                                          # pm: wikipedialithiumhydride2026, and Chapter 2


@figure("i1-04-problem-five-partners", size=(FULL, 2.35), kind="periodic-table",
        alt="An empty periodic table with numbers of the groups. Hydrogen stands at the top left. A is in group 1, period 4. B is in group 2, period 2. C is in group "
            "10, period 5. D is in group 14, period 3. E is in group 16, period 3.")
def five_partners(c):
    page(c, FULL, 2.35)
    k, x0, y0 = 0.72, 0.0, 5.85
    place = {s: ptable.cell(s) for s in el.SYMBOLS}
    for s, (g, p) in place.items():
        if p < -7.2 or 57 <= el.element(s).number <= 71 or 89 <= el.element(s).number <= 103:
            continue
        x, y = x0 + k * g, y0 + k * p
        mark = PARTNERS.get(s)
        c.polygon([(x - k / 2, y - k / 2), (x + k / 2, y - k / 2), (x + k / 2, y + k / 2), (x - k / 2, y + k / 2)],
                  fill=HYDRO if s == "H" else tint(PULL, 0.55) if mark else "white", color="muted", width=0.8)
        if s == "H":
            c.label((x, y), r"\mathrm{H}", pos="center")
        elif mark:
            c.label((x, y), rf"\mathbf{{{mark}}}", pos="center")
    for g in range(1, 19):
        top = -1 if g in (1, 18) else -2 if g in (2, *range(13, 18)) else -4
        c.label((x0 + k * g, y0 + k * (top + 0.5)), str(g), pos="above", size="footnotesize", color="muted", tick=True, gap=1.5)
    for p in range(1, 8):
        c.label((x0 + k * 0.5, y0 - k * p), str(p), pos="left", size="footnotesize", color="muted", tick=True, gap=2)


@figure("i1-04-problem-cell-of-lih", size=(0.6 * FULL, 2.65), kind="crystal",
        alt="A square, one face of the cell of LiH, with an edge of 408.3 pm. Five large yellow hydride ions stand at the four corners and in the middle, and "
            "four small lithium ions stand in the middle of the edges. The large and the small ions touch along the edges.")
def cell_of_lih(c):
    page(c, 0.6 * FULL, 2.65)
    k = 3.5 / EDGE
    big, x0, y0 = k * (EDGE / 2 - SMALL), 2.15, 1.85
    a = k * EDGE
    for u, v in ((0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)):
        c.circle((x0 + u * a, y0 + v * a), big, n=72, fill=tint(HYDRIDE, 0.62), color="ink", width=0.7)
        c.label((x0 + u * a + 0.55 * (2 * u - 1), y0 + v * a + 0.45 * (2 * v - 1)), r"\mathrm{H^-}", pos="center", tick=True)
    for u, v in ((0.5, 0), (0, 0.5), (1, 0.5), (0.5, 1)):
        el.atom(c, (x0 + u * a, y0 + v * a), "Li", r=k * SMALL, show="none")
        c.label((x0 + u * a + 0.26 * (2 * u - 1), y0 + v * a + 0.26 * (2 * v - 1)), r"\mathrm{Li^+}", pos="center", size="footnotesize", tick=True)
    c.path([(x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)], closed=True, width=1.0, dash="dashed")
    y = 0.32
    for x in (x0, x0 + a):
        c.segment((x, y - 0.12), (x, y + 0.12), width=0.9)
    c.arrow((x0 + a / 2 - 0.85, y), (x0, y), width=0.9)
    c.arrow((x0 + a / 2 + 0.85, y), (x0 + a, y), width=0.9)
    c.text((x0 + a / 2, y), "408.3 pm", size="footnotesize")


@figure("i1-04-problem-blue-advert", size=(0.8 * FULL, 2.0), kind="drawing",
        alt="An invented advertisement with a blue field and a drop. It says: Our hydrogen is blue. It comes from clean natural gas and gives nothing but water. Our "
            "plant catches up to 95 percent of the carbon dioxide.")
def blue_advert(c):
    w, h = 0.8 * FULL * 2.54, 2.0 * 2.54
    page(c, 0.8 * FULL, 2.0)
    c.rounded_rect(0.1, 0.1, w - 0.1, h - 0.1, 0.15, fill="white", color="ink", width=1.0)
    c.rounded_rect(0.1, h - 1.75, w - 0.1, h - 0.1, 0.15, fill="#1F5F99", color="ink", width=1.0)
    x, y = 1.15, h - 1.05
    t = np.linspace(math.radians(-212), math.radians(32), 50)
    c.polygon([(x, y + 0.62), *((x + 0.36 * math.cos(-a), y + 0.36 * math.sin(-a)) for a in t[::-1])][:1]
              + [(x + 0.36 * math.cos(a), y - 0.08 + 0.36 * math.sin(a)) for a in t[::-1]], fill="white", color=None)
    c.text((1.95, h - 0.93), STRUT + "Our hydrogen is BLUE.", pos="right", gap=0, size="Large", color="white")
    words(c, 0.6, 2.65, ("It comes from clean natural gas and gives nothing but water.", "Our plant catches up to 95 percent of the carbon dioxide."), lead=0.62)
    c.text((0.6, 0.75), STRUT + "Blue. For your children.", pos="right", gap=0, color="#1F5F99")


@figure("i1-04-problem-mass-of-tank", size=(FULL, 2.45), kind="drawing",
        alt="Left: a tank with thick walls, with 5.6 kg of hydrogen, 5.7 percent of the total mass. Right: a block of LiH with 5.6 kg of hydrogen in it, 12.7 percent "
            "of the total mass, and 0.78 kg of the hydride in each litre. A question mark stands for each total mass.")
def mass_of_tank(c):
    page(c, FULL, 2.45)
    for x, name, lines in ((0.1, "tank of pressed gas", ("hydrogen: 5.6 kg", "5.7 \\% of the total", "total mass: ?")),
                           (6.8, "block of lithium hydride", ("hydrogen: 5.6 kg", "12.7 \\% of the total", "LiH: 0.78 kg per litre", "total mass: ?", "volume: ?"))):
        card(c, x, 0.1, x + 6.55, 6.1)
        c.text((x + 3.27, 5.65), STRUT + name)
        words(c, x + 3.15, 4.3, lines, lead=0.58)
    c.rounded_rect(0.45, 1.0, 2.95, 4.75, 0.85, fill="#8C9096", color="ink", width=1.0)
    c.rounded_rect(0.8, 1.35, 2.6, 4.4, 0.6, fill="white", color="ink", width=0.8)
    c.rounded_rect(1.45, 4.75, 1.95, 5.1, 0.05, fill="#8C9096", color="ink", width=0.9)
    for u, v in ((1.25, 3.85), (2.0, 3.5), (1.4, 2.95), (2.1, 2.6), (1.25, 2.1), (1.95, 1.8)):
        bond(c, (u - 0.11, v), (u + 0.11, v + 0.05))
        for d in (-1, 1):
            c.circle((u + 0.12 * d, v + 0.03 * d), 0.1, n=24, fill=HYDRO, color="ink", width=0.7)
    x, y, s, d = 7.15, 1.75, 1.95, 0.55
    for p, f in (([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], "#F2EFE6"), ([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], "#FFFFFF"),
                 ([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], "#D9D4C4")):
        c.polygon(p, fill=f, width=1.0)
    c.label((x + s / 2, y + s / 2), r"\mathrm{LiH}", pos="center")
