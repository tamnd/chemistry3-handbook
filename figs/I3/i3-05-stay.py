"""I3, Chapter 5, the alkyls that stay. fig:mca-six-methyl, fig:mca-ring, fig:mca-crowd, fig:mca-three-ways, fig:mca-lead, fig:mca-check-choose."""

from _i3 import EDGE, EMPTY, METAL, OTHER, PHOSPHINE, RIGHT, SHORE, WRONG, page, panel, say
from _i3_alkyl import STICK, at, carbon, empty, group, hexamethyl, hs, hydrogen, line, metal, polar
from _i3_complex import draw, seen

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("i3-05-six-methyl-groups", size=(FULL, 2.85), aspect="auto", kind="three-views",
        alt="A ball model of six carbon atoms round tungsten. From the side three stand above and three below, the lower three closer together. From above the two triangles lie "
            "one over the other, and the lower one is smaller.")
def six(c):
    page(c, FULL, 2.85)
    mol = hexamethyl(False)
    panel(c, 0.1, 0.1, 6.6, 7.1, "from the side")
    panel(c, 6.85, 0.1, 13.35, 7.1, "from above")
    for o, turn, tilt, s in (((2.75, 3.4), 25, 12, 0.95), ((10.1, 3.65), 0, 90, 1.0)):
        spots = [(o[0] + s * seen(p, turn, tilt)[0], o[1] + s * seen(p, turn, tilt)[1]) for _, p in mol.atoms]
        for tri, hue in (((4, 5, 6), OTHER), ((1, 2, 3), EMPTY)):
            c.polygon([spots[k] for k in tri], fill=tint(hue, 0.88), color=hue, width=1.2)
        draw(c, o, mol, turn, tilt, s, letters=("C",) if tilt < 90 else ())
        if tilt == 90:
            for k in (1, 2, 3):
                c.label(spots[k], r"\mathrm{C}", pos="center", gap=0, size="scriptsize")
    say(c, 4.85, 4.95, "wide:", pos="right", color=EMPTY)
    say(c, 4.85, 4.5, "94 to 97°", pos="right", color=EMPTY)
    say(c, 4.85, 2.35, "narrow:", pos="right", color=OTHER)
    say(c, 4.85, 1.9, "75 to 78°", pos="right", color=OTHER)
    say(c, 3.35, 0.6, "angles C$-$W$-$C in one triangle", size="small")
    say(c, 10.1, 0.6, "The two triangles do not stand crosswise.", size="small")


@figure("i3-05-ring-that-cannot-lie-flat", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Left, a flat sheet with a metal, two carbon atoms and a filled hydrogen atom that looks at a dashed square. Right, a flat ring of a metal and four carbon atoms, seen "
            "at a slant. The two hydrogen atoms at the beta carbon stand above and below the ring, away from the dashed square.")
def ring(c):
    page(c, FULL, 2.75)
    panel(c, 0.1, 0.1, 6.6, 6.88, "an open chain: 0°")
    panel(c, 6.85, 0.1, 13.35, 6.88, "a ring: over 90°")
    c.polygon([(0.7, 1.1), (5.4, 1.1), (6.0, 5.95), (1.3, 5.95)], fill=tint(EMPTY, 0.9), color=EMPTY, width=0.9)
    m = (2.0, 2.2)
    a, b = at(m, 0.05, 1.85), at(m, 1.75, 2.25)
    h, e = at(m, 1.95, 1.1), at(m, 1.5, 0)
    for p, q in ((m, a), (a, b), (b, h)):
        line(c, p, q)
    hs(c, a, (170, 100), 0.52)
    hs(c, b, (75, 10), 0.52)
    metal(c, m, r=0.43)
    carbon(c, a, 0.28, r"\alpha", "small")
    carbon(c, b, 0.28, r"\beta", "small")
    hydrogen(c, h, True, 0.23, "small")
    c.arrow(at(h, -0.08, -0.3), at(e, 0.1, 0.36), color=OTHER, width=1.3)
    empty(c, e, 0.3)
    say(c, 3.35, 0.6, "The hydrogen gets there.")
    m = (8.45, 3.1)
    a, b, d, f = at(m, 1.15, -0.72), at(m, 2.85, -0.5), at(m, 3.3, 0.5), at(m, 1.6, 0.72)
    c.polygon([m, a, b, d, f], fill=tint(EMPTY, 0.9), color=None)
    for p, q in ((m, f), (f, d), (d, b)):
        line(c, p, q)
    for p in (f, d):
        for s in (1, -1):
            q = at(p, 0.1, 0.62 * s)
            line(c, p, q, width=1.3, colour=SHORE)
            hydrogen(c, q, False, 0.15)
        carbon(c, p, 0.2)
    for p, q in ((m, a), (a, b)):
        line(c, p, q, width=2.6)
    for p, on in ((a, False), (b, True)):
        for s in (1, -1):
            q = at(p, -0.02 if p == a else 0.08, 0.95 * s)
            line(c, p, q)
            hydrogen(c, q, on, 0.23 if on else 0.18, "small" if on else "footnotesize")
    metal(c, m, r=0.43)
    carbon(c, a, 0.28, r"\alpha", "small")
    carbon(c, b, 0.28, r"\beta", "small")
    empty(c, at(m, -0.1, -1.35), 0.3)
    say(c, 10.1, 0.6, "Up and down, and never to the metal.")


@figure("i3-05-closed-by-crowd", size=(0.9 * FULL, 2.45), aspect="auto", kind="drawing",
        alt="Left, a metal with four small groups and free room between them; a hydrogen atom of a neighbour reaches the metal. Right, a metal with four large groups that touch "
            "each other; the neighbour stays outside.")
def crowd(c):
    w = 0.9 * FULL
    page(c, w, 2.45)
    half = 2.54 * w / 2
    for k, (title, r, far, words) in enumerate((("small groups", 0.52, 1.25, "a way in is left"), ("large groups", 0.82, 1.17, "no way in"))):
        x0 = 0.1 + k * half
        panel(c, x0, 0.1, x0 + half - 0.2, 6.1, title)
        o = (x0 + 2.45, 3.05)
        for a in (90, 180, 270, 0):
            p = polar(o, a, far)
            line(c, o, p, width=2.4)
        for a in (90, 180, 270, 0):
            c.circle(polar(o, a, far), r, fill=tint(PHOSPHINE, 0.72 if k else 0.8), color=PHOSPHINE, width=1.1)
        metal(c, o, r=0.4)
        far_h, up = (1.02, 45) if k == 0 else (2.02, 38)
        h = polar(o, up, far_h)
        q = polar(h, 45, 0.75)
        end = polar(h, 45, 1.5)
        line(c, h, q)
        line(c, q, end)
        carbon(c, q)
        group(c, end, "M")
        hydrogen(c, h, True, 0.2)
        say(c, x0 + half / 2 - 0.1, 0.55, words, color=WRONG if k == 0 else RIGHT)


@figure("i3-05-three-ways-to-close", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Three columns. At the chain: benzyl on manganese, no beta hydrogen, among the most stable of its kind. At the metal: titanium with four methyl groups and a neighbour "
            "with two hands on the two empty places, lasts much better than without. By the shape: a ring of platinum and four carbon atoms, falls apart at 120 degrees and not at 60.")
def three(c):
    page(c, FULL, 2.95)
    titles = ("at the chain", "at the metal", "by the shape")
    lines = (("no beta hydrogen", "Methyl and benzyl were", "the most stable among", "simple alkyls of Mn."), ("no empty place", "Lasts much better than", "the same titanium with", "two places empty."),
             ("no common plane", "Two open butyl groups go", "at 60 °C, the ring goes", "at 120 °C."))
    w = 4.4
    for k in range(3):
        x = 0.05 + k * (w + 0.08)
        panel(c, x, 0.05, x + w, 7.4, titles[k])
        say(c, x + w / 2, 2.55, lines[k][0], color=RIGHT)
        for n in range(3):
            say(c, x + w / 2, 1.75 - 0.45 * n, lines[k][1 + n], size="small")
    m = (1.05, 4.0)
    a = at(m, 0.35, 1.25)
    line(c, m, a)
    ringc = at(a, 1.65, 0.3)
    pts = [polar(ringc, 190 + 60 * n, 0.62) for n in range(6)]
    line(c, a, pts[0])
    for n in range(6):
        line(c, pts[n], pts[(n + 1) % 6], width=1.6)
    c.circle(ringc, 0.36, fill=None, color=STICK, width=1.3)
    metal(c, m, "Mn")
    group(c, a, "CH_2")
    say(c, a[0] + 0.05, a[1] + 0.42, r"$\alpha$", size="small")
    c.arrow((2.35, 4.15), at(pts[0], -0.02, -0.13), color=OTHER, width=1.0)
    say(c, 2.3, 3.9, r"$\beta$, without H", size="small", color=OTHER, pos="right")
    m = (0.13 + w + w / 2, 4.75)
    ways = ((-1.25, 0.45), (1.25, 0.45), (0, 1.15), (0, -1.0))
    for way in ways:
        line(c, m, at(m, *way))
        group(c, at(m, *way), "CH_3")
    l, r = at(m, -1.05, -0.72), at(m, 1.05, -0.72)
    hue = PHOSPHINE
    for p in (l, r):
        line(c, m, p, colour=hue)
    c.path([l, at(l, -0.35, -0.55), at(m, -0.55, -1.72), at(m, 0.55, -1.72), at(r, 0.35, -0.55), r], color=hue, width=2.0)
    for p in (l, r):
        c.circle(p, 0.15, fill=tint(hue, 0.55), color=hue, width=1.1)
    metal(c, m, "Ti")
    o = (0.05 + 2 * (w + 0.08) + 1.35, 4.65)
    pts = [at(o, 0.55, 1.05), at(o, 1.75, 1.05), at(o, 2.2, 0.0), at(o, 1.15, -0.85)]
    for p, q in zip([o, *pts], [*pts, o], strict=True):
        line(c, p, q)
    for p in pts:
        group(c, p, "CH_2")
    for way in ((-0.85, 0.45), (-0.55, -0.85)):
        line(c, o, at(o, *way), colour=PHOSPHINE)
        group(c, at(o, *way), "P", colour=PHOSPHINE)
    metal(c, o, "Pt")


@figure("i3-05-lead-in-petrol", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A line of years from 1920 to 2025. A bar begins in the 1920s with the words sale begins, harm known. Marks: Japan 1986, Austria 1989, USA 1996, European Union, United "
            "Kingdom and India 2000, Algeria 2021 as the last country. The bar gets paler toward the end.")
def lead(c):
    page(c, FULL, 2.55)
    x = lambda year: 0.8 + (year - 1920) * 11.7 / 105
    y = 2.6
    for a, b, k in ((1922, 1986, 0.35), (1986, 2000, 0.6), (2000, 2021, 0.85)):
        c.polygon([(x(a), y), (x(b), y), (x(b), y + 0.6), (x(a), y + 0.6)], fill=tint(METAL, k), color=None)
    c.segment((0.5, y), (13.1, y), color="ink", width=1.0)
    for year in range(1920, 2021, 20):
        c.segment((x(year), y), (x(year), y - 0.12), color="ink", width=1.0)
        say(c, x(year), y - 0.42, f"${year}$", size="small")
    say(c, x(1954), y + 0.3, "lead in petrol", color="white")
    c.segment((x(1924), y + 0.6), (x(1924), 4.4), color=WRONG, width=1.2)
    say(c, x(1924) - 0.35, 5.75, "The sale begins.", pos="right", size="small", color=WRONG)
    say(c, x(1924) - 0.35, 5.3, "Workers die of it.", pos="right", size="small", color=WRONG)
    say(c, x(1924) - 0.35, 4.85, "The harm is known.", pos="right", size="small", color=WRONG)
    marks = ((1986, "Japan", 4.0, 1986), (1989, "Austria", 4.75, 1988), (1996, "USA", 5.5, 1993), (2000, "EU, UK, India", 3.95, 2008.5), (2021, "Algeria", 5.2, 2019))
    for year, who, high, tx in marks:
        c.path([(x(year), y + 0.02), (x(year), y + 0.6), (x(year), high - 0.25)], color=EDGE, width=1.0)
        c.circle((x(year), y + 0.3), 0.08, fill="white", color=EDGE, width=1.0)
        hue = "ink"
        side = "left" if year < 1997 else "right" if year == 2000 else "center"
        px = x(year) + {"left": 0.1, "right": -0.1, "center": -0.25}[side]
        say(c, px, high, who, pos=side, size="small", color=hue)
    say(c, x(2021) - 0.25, 5.65, "the last:", size="small")
    say(c, 6.7, 1.35, "The bond of about 160 kJ/mol breaks in the heat. That was the reason to use it.")
    say(c, 6.7, 0.75, "The lead stays: in the air, in the dust, in children.", color=WRONG)


@figure("i3-05-check-choose-the-alkyl", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Four metals M. 1: an ethyl group and one dashed square. 2: four methyl groups and two dashed squares. 3: an ethyl group and five neighbours that stay. 4: a benzyl "
            "group and five neighbours that stay.")
def choose(c):
    page(c, FULL, 2.6)
    w = 3.3
    foot = (("one place", "empty"), ("two places", "empty"), ("six places full,", "all stay"), ("six places full,", "all stay"))
    for k in range(4):
        x = 0.05 + 3.36 * k
        panel(c, x, 0.05, x + w - 0.03, 6.55)
        c.circle((x + 0.38, 6.15), 0.22, fill="white", color=EDGE, width=1.0)
        c.label((x + 0.38, 6.15), str(k + 1), pos="center", gap=0, size="small")
        for n in range(2):
            say(c, x + w / 2, 0.95 - 0.45 * n, foot[k][n], size="small")
        m = (x + 1.25, 2.9)
        if k == 1:
            m = (x + 1.6, 3.3)
            for way in ((0, 1.25), (0, -1.25), (-1.05, 0.55), (1.05, 0.55)):
                line(c, m, at(m, *way))
                group(c, at(m, *way), "CH_3")
            for s in (-1, 1):
                empty(c, at(m, 1.05 * s, -0.55), 0.24)
            metal(c, m)
            continue
        if k > 1:
            for way in ((0.8, 0.0), (-0.8, 0.0), (0, -0.8), (0.55, 0.5), (-0.55, -0.5)):
                line(c, m, at(m, *way))
                c.circle(at(m, *way), 0.14, fill=SHORE, color=EDGE, width=0.9)
        else:
            empty(c, at(m, 1.15, 0))
        a = at(m, 0, 1.3)
        line(c, m, a)
        if k < 3:
            b = at(a, 1.1, 0.5)
            line(c, a, b)
            group(c, b, "CH_3")
        else:
            o = at(a, 1.1, 0.85)
            pts = [polar(o, 217 + 60 * n, 0.55) for n in range(6)]
            line(c, a, pts[0])
            for n in range(6):
                line(c, pts[n], pts[(n + 1) % 6], width=1.6)
            c.circle(o, 0.32, fill=None, color=STICK, width=1.3)
        metal(c, m)
        group(c, a, "CH_2")
