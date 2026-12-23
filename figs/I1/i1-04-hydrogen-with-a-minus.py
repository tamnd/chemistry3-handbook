"""I1, Chapter 4, Section 2: the ladder of lithium hydride, the size of the hydride ion, and three kinds of hydride."""

from _i1_02 import SIZE, say
from _i1_04 import (DOWN, UP, FULL, HEAT, HYDRIDE, MARK, NARROW, STRUT, card, el, ions, level, np, page, step, tint,
                    words)

from chb.figlib import chem as ch
from chb.figlib import figure, ptable

SALT, SHARE, METAL, DOUBT = "#F5C518", "#A9CBEA", "#B9C0C8", "#FFFFFF"
SALTY = ("Li", "Na", "K", "Rb", "Cs", "Ca", "Sr", "Ba")
SHARED = ("B", "C", "N", "O", "F", "Si", "P", "S", "Cl", "Ge", "As", "Se", "Br", "Sn", "Sb", "Te", "I")
GAPS = ("Sc", "Y", "Ti", "Zr", "Hf", "V", "Nb", "Ta", "Cr", "Ni", "Pd", "Cu")       # the list of libretextssaito2026
BORDER = ("Be", "Mg", "Al")


@figure("i1-04-hydride-ladder", size=(FULL, 3.3), kind="energy-profile",
        alt="A ladder to scale for one mole of LiH. From the elements up: 159.4 to free the lithium atoms, 218.0 for the hydrogen atoms, "
            "526.4 to take the electron, then only 79.0 down when hydrogen takes it. The heat of formation leads 90.5 down from the elements "
            "to the crystal. A long arrow of 915.3 kJ/mol joins the crystal and the free ions.")
def hydride_ladder(c):
    page(c, FULL, 3.3)
    k, y0, w, x = 0.0064, 1.55, 1.85, 3.1
    e = (159.37, 217.97, 526.41, -78.98)
    say(HEAT["Li(g)"], e[0], 2)
    assert round(sum(e), 2) == 824.77 and round(sum(e) + 90.54, 2) == 915.31
    names = ("to vapour", "to atoms", "electron out", "electron in")
    rungs = (r"\mathrm{Li(g) + \tfrac12\,H_2(g)}", r"\mathrm{Li(g) + H(g)}", r"\mathrm{Li^+(g) + H(g) + e^-}", r"\mathrm{Li^+(g) + H^-(g)}")
    c.segment((0.3, y0), (x, y0), width=1.5)
    c.label((0.35, y0), r"\mathrm{Li(s) + \tfrac12\,H_2(g)}", pos="above right", gap=3, size="footnotesize")
    at = 0.0
    for i, (v, name) in enumerate(zip(e, names, strict=True)):
        a, b = y0 + k * at, y0 + k * (at + v)
        up = v > 0
        if i == 3:
            step(c, x, a, b, width=2.2)
            c.label((x, (a + b) / 2 + 0.03), rf"\text{{{name}}}\ {{-}}{abs(v):.1f}", pos="right", gap=6, color=DOWN, size="footnotesize")
        else:
            step(c, x, a, b, width=2.2)
            c.label((x, (a + b) / 2 + (0.33 if i == 0 else 0)), rf"\text{{{name}}}\ {{+}}{v:.1f}", pos="left", gap=5, color=UP, size="footnotesize")
        at += v
        level(c, x, y0 + k * at, w, rungs[i], pos="below" if i < 2 else "above" if i == 2 else "below", at=0.62 if i < 3 else 0.35)
        x += w
        if not up:
            break
    top, low = y0 + k * at, y0 - k * 90.54
    c.segment((x - w, top), (x + 0.6, top), width=1.5)
    c.segment((3.1, y0), (x + 0.6, y0), color="muted", width=0.6, dash="dashed")
    c.segment((0.3, low), (x + 0.6, low), width=1.8)
    c.label((5.6, low), r"\mathrm{LiH(s)}", pos="below", gap=4)
    step(c, 0.6, y0, low, r"\text{heat of formation}\ {-}90.5", pos="right", width=2.2)
    xx = x + 0.2
    c.arrow((xx, low), (xx, top), color=MARK, width=3.0)
    words(c, xx + 0.2, (low + top) / 2 + 0.5, ("lattice", "enthalpy"), color=MARK)
    c.label((xx + 0.2, (low + top) / 2 - 0.4), "+915.3", pos="right", gap=0, color=MARK)
    c.text((xx + 0.2, (low + top) / 2 - 0.86), STRUT + "kJ/mol", pos="right", gap=0, color=MARK, size="footnotesize")


def layer(c, x, y, k, d, cation, anion, ra, rb, n=3, small="footnotesize", bare=None):
    """n by n ions of rock salt, d pm apart, with the lower left centre at (x, y)."""
    for i in range(n):
        for j in range(n):
            minus = (i + j) % 2 == 0
            if (i, j) == bare:                               # the arrow of the radius stands here, so no letters
                f = tint(HYDRIDE, 0.62) if anion == "H" else "#" + el.element(anion).fill
                c.circle((x + k * d * i, y + k * d * j), k * rb, n=72, fill=f, color="ink", width=0.7)
                continue
            ions(c, x + k * d * i, y + k * d * j, anion if minus else cation, k * (rb if minus else ra), -1 if minus else 1, size=small)


@figure("i1-04-size-of-h-minus", size=(FULL, 2.6), kind="crystal",
        alt="Two layers of ions at one scale. Left NaH: the centres are 244 pm apart, the sodium ions have a radius of 98.7 pm and the "
            "hydride ions 145 pm. Right NaF: the centres are 231.7 pm apart, and the fluoride ions have 133 pm. The hydride ions are the "
            "largest balls of the picture.")
def size_of_hydride(c):
    page(c, FULL, 2.6)
    k = 0.0068
    for x, d, an, rb, f, name in ((1.15, 244.0, "H", 145.3, "NaH", "145 pm"), (8.0, 231.7, "F", 133.0, "NaF", "133 pm")):
        assert abs(d - SIZE["Na"] - rb) < 0.1
        y = 1.9
        layer(c, x, y, k, d, "Na", an, SIZE["Na"], rb, bare=(2, 2))
        s = k * d
        c.brace((x + s, 0.5), (x, 0.5), f"{d:g} pm", math=False, size="footnotesize")
        for u in (x, x + s):
            c.segment((u, y - 0.25), (u, 0.52), color="muted", width=0.6, dash="dashed")
        u, v = x + 2 * s, y + 2 * s
        c.arrow((u, v), (u + 0.707 * k * rb, v + 0.707 * k * rb), color=MARK, width=1.4)
        c.text((x + 2 * s, 0.35), rf"$\mathrm{{{f}}}$", pos="center")
        c.text((u + k * rb, v + 0.45), name, pos="right", gap=2, size="footnotesize", color=MARK)


@figure("i1-04-three-views-hydride", size=(FULL, 2.35), panels=3, kind="three-views",
        alt="Three views of sodium hydride. What you see: a heap of grey powder on a dish. What the particles do: sodium ions and larger "
            "hydride ions in rows, each between ions of the other kind. What the symbols say: Na plus and H minus, and the formula NaH.")
def three_views_hydride(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(0.8, 2.6), (1.6, 1.7), (8.4, 1.7), (9.2, 2.6)], width=1.4)
    t = np.linspace(0, np.pi, 40)
    heap = [(5 - 3.6 * np.cos(a), 2.2 + 3.1 * np.sin(a) ** 1.7) for a in t]
    see.path([(1.25, 2.2), *heap, (8.75, 2.2)], closed=True, fill="#C4C8CC", width=0.9)
    rng = np.random.default_rng(4)
    for _ in range(150):
        a, b = rng.uniform(-3.4, 3.4), rng.uniform(0.02, 0.97)
        high = 3.1 * (1 - (a / 3.6) ** 2) ** 0.85
        see.circle((5 + a, 2.2 + b * high), rng.uniform(0.05, 0.11), n=10, fill=("#8D949B", "#AEB4BA", "#E3E6E9")[rng.integers(3)], color=None)
    k = 0.0112
    for i in range(4):
        for j in range(4):
            minus = (i + j) % 2 == 0
            ions(do, 1.2 + 2.55 * i, 0.95 + 2.5 * j, "H" if minus else "Na", k * (118 if minus else 77.5), -1 if minus else 1,
                 size="scriptsize")
    symbols.label((5, 6.6), r"\mathrm{Na^+}\quad \mathrm{H^-}", pos="center", size="large")
    symbols.arrow((5, 5.7), (5, 4.4), width=1.4)
    symbols.label((5, 3.4), r"\mathrm{NaH}", pos="center", size="large")
    symbols.text((5, 1.7), "one to one", size="footnotesize")


@figure("i1-04-map-of-hydrides", size=(FULL, 3.2), kind="periodic-table",
        alt="The periodic table with three colours. Groups 1 and 2 except beryllium and magnesium: salt-like. Groups 13 to 17, the lighter "
            "elements: molecular. Twelve metals of the middle block, among them titanium, nickel, palladium and copper: metallic. "
            "Beryllium, magnesium and aluminium are marked as doubtful. The other boxes are pale.")
def map_of_hydrides(c):
    fill = {**dict.fromkeys(SALTY, SALT), **dict.fromkeys(SHARED, SHARE), **dict.fromkeys(GAPS, METAL), "H": "#FFFFFF"}
    at = ptable.ptable(c, colours=fill)
    for s in BORDER:
        x, y = at[s]
        c.polygon([(x - 0.44, y - 0.44), (x + 0.44, y - 0.44), (x + 0.44, y + 0.44), (x - 0.44, y + 0.44)], color="#BE123C", width=1.6)
    for i, (colour, word) in enumerate(((SALT, "salt-like: holds $\\mathrm{H^-}$"), (SHARE, "molecular: shares"), (METAL, "metallic: in the gaps"),
                                        (None, "doubtful"))):
        x, y = 3.2 + 5.0 * (i % 2), -0.75 - 0.95 * (i // 2)
        if colour:
            c.polygon([(x - 0.35, y - 0.3), (x + 0.35, y - 0.3), (x + 0.35, y + 0.3), (x - 0.35, y + 0.3)], fill=colour, width=0.7)
        else:
            c.polygon([(x - 0.35, y - 0.3), (x + 0.35, y - 0.3), (x + 0.35, y + 0.3), (x - 0.35, y + 0.3)], color="#BE123C", width=1.6)
        c.text((x + 0.5, y), STRUT + word, pos="right", gap=0, size="footnotesize")


@figure("i1-04-hydrogen-in-palladium", size=(FULL, 2.8), kind="crystal",
        alt="Two pictures of a layer of palladium atoms at one scale. Before: 13 large grey balls that touch, 389 pm for the edge of a cell. "
            "After: the same pattern, a little wider, 403 pm, and small yellow hydrogen atoms in 8 of the 12 gaps between the balls.")
def palladium(c):
    page(c, FULL, 2.8)
    k, r = 0.0056, 389 / 2 ** 1.5
    fill = {(1, 0), (0, 1), (2, 1), (1, 2), (3, 2), (0, 3), (4, 1), (3, 4)}
    gaps = [(i, j) for i in range(5) for j in range(5) if (i + j) % 2]
    assert len(gaps) == 12 and fill <= set(gaps)
    for x, a, name, what in ((0.9, 389, "before", "Pd"), (7.05, 403, "after", "PdH_{0.7}")):
        y = 1.75
        for i in range(5):
            for j in range(5):
                p = (x + k * a * i / 2, y + k * a * j / 2)
                if (i + j) % 2 == 0:
                    c.circle(p, k * r, n=60, fill="#C6CDD4", color="ink", width=0.7)
                    if i % 2 == 0:
                        c.label(p, r"\mathrm{Pd}", pos="center", size="footnotesize", tick=True)
                elif a == 403 and (i, j) in fill:
                    c.circle(p, k * 45, n=30, fill=HYDRIDE, color="ink", width=0.7)
        for u in (0, 1):
            c.segment((x + k * a * u, y), (x + k * a * u, 0.72), color="muted", width=0.6, dash="dashed")
        c.brace((x + k * a, 0.7), (x, 0.7), f"{a} pm", math=False, size="footnotesize")
        c.text((x + 1.62 * k * a, 0.4), rf"{name}: $\mathrm{{{what}}}$", size="footnotesize")
    c.circle((12.9, 3.6), k * 45, n=30, fill=HYDRIDE, color="ink", width=0.7)
    c.text((12.9, 3.1), "H", size="footnotesize")


def hball(c, x, y, r, own):
    c.circle((x, y), r, n=48, fill=HYDRIDE if own else "white", color="ink", width=0.8)
    c.label((x, y), r"\mathrm{H}", pos="center", size="footnotesize", tick=True)


@figure("i1-04-hydride-and-water", size=(FULL, 2.0), kind="particles",
        alt="Before and after. Before: a hydride ion with its pair of electrons beside a water molecule, and an arrow from the pair to one "
            "hydrogen of the water. After: a hydrogen molecule with one yellow and one white atom, and a hydroxide ion with a minus. On "
            "both sides there are three hydrogens, one oxygen and the charge minus one.")
def hydride_and_water(c):
    page(c, FULL, 2.0)
    y, r = 3.2, 0.42
    c.circle((1.2, y), 0.95, n=72, fill=tint(HYDRIDE, 0.55), color="ink", width=0.8)
    c.label((1.2, y), r"\mathrm{H^-}", pos="center")
    for s in (-0.11, 0.11):
        c.circle((1.85, y + s), 0.055, fill="ink")
    c.text((2.6, y), "+", size="normalsize")
    ox = 4.75
    hball(c, ox - 0.92, y, r, False)
    hball(c, ox + 0.23, y + 0.89, r, False)
    c.circle((ox, y), 0.62, n=60, fill="#" + el.COMMON["O"][0], color="ink", width=0.8)
    c.label((ox, y), r"\mathrm{O}", pos="center", color="white")
    t = np.linspace(0, 1, 25)
    c.path([(1.95 + 1.75 * u, y + 0.2 + 3.6 * u * (1 - u) * 0.85 + 0.28 * u) for u in t], color=MARK, width=1.6, arrow="->")
    c.arrow((6.0, y), (7.25, y), width=1.8)
    hx = 8.35
    hball(c, hx, y, r, True)
    hball(c, hx + 0.66, y, r, False)
    c.text((9.95, y), "+", size="normalsize")
    ox = 11.35
    hball(c, ox + 0.23, y + 0.89, r, False)
    c.circle((ox, y), 0.62, n=60, fill="#" + el.COMMON["O"][0], color="ink", width=0.8)
    c.label((ox, y), r"\mathrm{O}", pos="center", color="white")
    c.label((ox + 0.7, y + 1.15), "-", pos="right", gap=1, size="normalsize")
    for x, f in ((3.2, r"\mathrm{H^- + H_2O}"), (10.2, r"\mathrm{H_2 + OH^-}")):
        c.label((x, 1.35), f, pos="center")
        c.label((x, 0.75), r"3\ \mathrm{H},\quad 1\ \mathrm{O},\quad\text{charge }{-}1", pos="center", size="footnotesize")


@figure("i1-04-check-which-kind", size=(NARROW, 2.0), kind="drawing",
        alt="Six cards. NaH: a solid that must be kept from water. CaH2: a solid, and its metal is in group 2. CH4: a gas in every kitchen "
            "with a gas stove. HCl: a gas, 18 percent of a charge at each end. PdH0.7: it conducts like a metal. MgH2: a solid, and people "
            "argue how much is shared.")
def which_kind(c):
    page(c, NARROW, 2.0)
    cards = (("NaH", "a grey solid that", "must stay dry"), ("CaH_2", "a solid, its metal", "is in group 2"),
             ("CH_4", "the gas of a", "gas stove"), ("HCl", "a gas, 18 \\% of a", "charge at each end"),
             ("PdH_{0.7}", "a solid that", "conducts current"), ("MgH_2", "a solid, and", "people argue"))
    for i, (f, *lines) in enumerate(cards):
        x, y = 0.1 + 4.0 * (i % 3), 2.62 - 2.5 * (i // 3)
        card(c, x, y, x + 3.88, y + 2.35)
        c.label((x + 1.94, y + 1.8), rf"\mathrm{{{f}}}", pos="center", size="normalsize")
        words(c, x + 1.94, y + 1.05, lines, pos="center")
