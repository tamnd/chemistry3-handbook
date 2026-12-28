"""P9, Chapter 10: the molecules. Where the light goes in, road one and road two with their hooks, four carbonyl compounds, the lists of products, two ketones.

The hooks of the two roads come from the records mechanisms/butan-2-one-road-one.yaml and mechanisms/pentan-2-one-road-two.yaml, which count the electrons.
"""

from _p9_10 import FILL, FULL, GREY, INK, LIGHT, MARK, REACT, UNKNOWN, WRONG, atom, bold, bond, card, dot, figure, lines, math, molecules, np, page, ray, sketch, step, tint, words

R3 = math.sqrt(3) / 2


def lobe(c, x, y, a, long, wide, color, sign=True):
    """A lobe of an orbital that starts at (x, y) and points to the angle a. sign: filled strongly for one sign and weakly for the other."""
    t = np.linspace(0, 2 * np.pi, 60)
    u, v = long * (1 - np.cos(t)) / 2, wide * np.sin(t) * np.sin(t / 2) * 0.62
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    c.polygon([(x + p * ca - q * sa, y + p * sa + q * ca) for p, q in zip(u, v, strict=True)], fill=tint(color, 0.45 if sign else 0.82), color=color, width=0.9, layer=FILL)


@figure("p9-10-where-the-light-goes-in", size=(FULL, 2.7), aspect="auto", kind="orbital",
        alt="Two drawings of a C=O group. Left, at rest: a grey lone pair with two electrons at the oxygen, lying in the plane, and an empty cloud above and below. "
            "Right, after a photon: one electron is left in the lone pair, and one is in the cloud above and below the plane.")
def goes_in(c):
    """fig:ktn-goes-in."""
    page(c, 2.7)
    for x, title, after in ((1.5, "before", False), (8.6, "after", True)):
        words(c, x + 1.2, 6.5, bold(title), color=LIGHT if after else INK)
        y = 3.55
        for q, sign in ((x, 1), (x + 2.0, -1)):
            for a in (90, -90):
                if after:
                    lobe(c, q, y + math.copysign(0.13, a), a, 1.35, 0.95, LIGHT, (a > 0) == (sign > 0))
                else:
                    c.path([(q - 0.38 * math.sin(t) * math.sin(t / 2), y + math.copysign(0.13, a) + math.copysign(1.35, a) * (1 - math.cos(t)) / 2) for t in np.linspace(0, math.tau, 50)], color=GREY, width=0.8, dash="dashed")
        lobe(c, x + 2.0, y, 40, 1.2, 0.8, GREY)
        lobe(c, x + 2.0, y, 220, 1.2, 0.8, GREY, False)
        bond(c, (x, y), (x + 2.0, y), 1, (0.22, 0.22))
        for q, t in ((x, "C"), (x + 2.0, "O")):
            c.circle((q, y), 0.2, fill="white", color=None, layer=MARK)
            atom(c, q, y, t)
        bond(c, (x, y), (x - 0.05, y + 0.55), 1, (0.2, 0))
        bond(c, (x, y), (x - 1.1, y - 0.55), 1, (0.2, 0))
        px, py = x + 2.0 + 0.85 * math.cos(math.radians(40)), y + 0.85 * math.sin(math.radians(40))
        if after:
            dot(c, px, py)
            dot(c, x, y + 1.05)
        else:
            dot(c, px, py)
            dot(c, 2 * (x + 2.0) - px, 2 * y - py)
    ray(c, (5.3, 3.9), (7.0, 3.9))
    words(c, 6.15, 4.25, "a photon", color=LIGHT)
    lines(c, 0.35, 1.35, ["grey: lone pair with two electrons", "dashed: the empty π* cloud"], pos="right")
    lines(c, 7.4, 1.35, ["one electron stays at the oxygen,", "one is in the π* cloud"], pos="right")


def named(c, x, y, text, color=INK):
    words(c, x, y, text, color=color)


@figure("p9-10-road-one", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="Butan-2-one in three states. First, two half-headed arrows start at the bond between the C=O carbon and the ethyl group and end at the two carbon atoms. "
            "Then an acetyl radical and an ethyl radical, with two more half-headed arrows and one whole arrow. Then a methyl radical, carbon monoxide and an ethyl radical.")
def road_one(c):
    """fig:ktn-road-one. The moving form is interactive/road-one."""
    page(c, 2.6)
    m = molecules.mechanism("mechanisms/butan-2-one-road-one.yaml")
    for k, x in ((1, 0.7), (2, 4.85), (3, 9.6)):
        molecules.state(c, m, k, (x, 3.0), letters="all", pairs="all")
    ray(c, (0.35, 5.7), (1.15, 4.95))
    words(c, 0.2, 6.05, "a photon has been taken", "right", color=LIGHT)
    for x in (3.72, 8.5):
        step(c, (x, 3.0), (x + 0.55, 3.0))
    named(c, 1.9, 1.95, "butan-2-one, excited")
    named(c, 5.5, 1.95, "acetyl")
    named(c, 7.6, 1.95, "ethyl")
    named(c, 9.6, 1.95, "methyl")
    named(c, 10.8, 1.95, "CO")
    named(c, 12.4, 1.95, "ethyl")
    lines(c, 0.2, 1.1, ["Two hooks: each carbon atom takes one", "of the two electrons of the bond."], pos="right")
    lines(c, 7.0, 1.1, ["The acyl radical can break once more,", "if there is enough energy."], pos="right")


@figure("p9-10-road-two", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="Pentan-2-one bent into a ring of six. Three half-headed arrows move a hydrogen atom from the third carbon atom to the oxygen. Then a biradical with four half-headed arrows. "
            "Then an enol and ethene. The enol later turns into acetone.")
def road_two(c):
    """fig:ktn-road-two. The moving form is interactive/road-two."""
    page(c, 3.0)
    m = molecules.mechanism("mechanisms/pentan-2-one-road-two.yaml")
    for k, x in ((1, 0.5), (2, 5.0), (3, 9.5)):
        molecules.state(c, m, k, (x, 3.4), letters="all", pairs=())
    for x in (3.85, 8.35):
        step(c, (x, 4.3), (x + 0.75, 4.3))
    for (x, y), t in (((2.09, 3.74), "α"), ((2.55, 4.0), "β"), ((3.45, 5.15), "γ")):
        words(c, x, y, t, color=UNKNOWN)
    ray(c, (0.1, 6.7), (0.85, 5.95))
    words(c, 0.95, 6.85, "a photon has been taken", "right", color=LIGHT)
    lines(c, 2.0, 2.05, ["the hydrogen atom", "changes its owner"])
    lines(c, 6.55, 2.05, ["a biradical: the bond", "between α and β opens"])
    words(c, 10.6, 2.05, "an enol")
    words(c, 12.45, 2.05, "ethene")
    words(c, 10.6, 1.05, "later: acetone", color=REACT)
    step(c, (10.6, 1.8), (10.6, 1.3), color=REACT)


ACETONE = ({"a": (0, 0), "b": (R3, 0.5), "o": (R3, 1.45, "O"), "e": (2 * R3, 0)}, [("a", "b", 1), ("b", "o", 2), ("b", "e", 1)])
PENTANONE = ({"a": (0, 0), "b": (R3, 0.5), "o": (R3, 1.45, "O"), "e": (2 * R3, 0), "f": (3 * R3, 0.5), "g": (4 * R3, 0)},
             [("a", "b", 1), ("b", "o", 2), ("b", "e", 1), ("e", "f", 1), ("f", "g", 1)])


@figure("p9-10-which-road", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Four carbonyl compounds. Acetone and pentan-3-one have no hydrogen on a third carbon atom: only road one is open. Pentan-2-one and hexanal have one, marked in blue: both roads are open.")
def which(c):
    """fig:ktn-which-road."""
    page(c, 3.0)
    s = 0.75
    p3 = ({"z": (-R3, 0.5), "a": (0, 0), "b": (R3, 0.5), "o": (R3, 1.45, "O"), "e": (2 * R3, 0), "f": (3 * R3, 0.5)}, [("z", "a", 1), ("a", "b", 1), ("b", "o", 2), ("b", "e", 1), ("e", "f", 1)])
    hexanal = ({"h": (0, 0, "H"), "b": (R3, 0.5), "o": (R3, 1.45, "O"), "e": (2 * R3, 0), "f": (3 * R3, 0.5), "g": (4 * R3, 0), "i": (5 * R3, 0.5), "j": (6 * R3, 0)},
               [("h", "b", 1), ("b", "o", 2), ("b", "e", 1), ("e", "f", 1), ("f", "g", 1), ("g", "i", 1), ("i", "j", 1)])
    for x, y, name, (atoms, bonds), third in ((1.2, 4.75, "acetone", ACETONE, None), (1.35, 1.35, "pentan-3-one", p3, None), (7.3, 4.75, "pentan-2-one", PENTANONE, "g"), (7.3, 1.35, "hexanal", hexanal, "g")):
        if third:
            a, b = atoms[third][:2]
            c.circle((x + s * a, y + s * b), 0.22, fill=tint(UNKNOWN, 0.6), color=UNKNOWN, width=0.8, layer=FILL)
        sketch(c, x, y, atoms, bonds, s)
        words(c, x + 0.65, y - 0.6, name)
    words(c, 3.1, 7.1, bold("no third carbon atom"), color=WRONG)
    words(c, 9.4, 7.1, bold("a hydrogen on the third one"), color=UNKNOWN)
    c.segment((6.3, 0.3), (6.3, 7.3), color=GREY, width=0.7)
    words(c, 3.1, 6.6, "only road one")
    words(c, 9.4, 6.6, "road one and road two")
    words(c, 9.9, 4.25, "third", color=UNKNOWN)
    words(c, 9.95, 0.8, "third", color=UNKNOWN)


@figure("p9-10-check-products", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Pentan-2-one on top and four lists. A: a propyl radical and an acetyl radical, later CO. B: ethene and acetone, by way of an enol. C: propene and acetone. D: ethanol and an acetone molecule.")
def products(c):
    """fig:ktn-check-products."""
    page(c, 2.9)
    sketch(c, 4.7, 5.85, *PENTANONE, 0.8)
    words(c, 7.8, 6.4, "pentan-2-one, $\\mathrm{C_5H_{10}O}$", "right")
    for k, (name, first, second, more) in enumerate((("A", "C_3H_7", "CH_3CO", "later also CO"), ("B", "C_2H_4", "CH_3COCH_3", "by way of an enol"), ("C", "C_3H_6", "CH_3COCH_3", ""), ("D", "C_2H_5OH", "CH_3COCH_3", ""))):
        x, y = (0.25, 6.85)[k % 2], (3.0, 0.45)[k // 2]
        card(c, x, y, x + 6.35, y + 2.0, GREY)
        words(c, x + 0.4, y + 1.55, bold(name))
        atom(c, x + 1.7, y + 1.1, first, INK)
        atom(c, x + 3.0, y + 1.1, "+", INK)
        atom(c, x + 4.4, y + 1.1, second, INK)
        if name == "A":
            dot(c, x + 2.25, y + 1.13)
            dot(c, x + 5.12, y + 1.13)
        if more:
            words(c, x + 3.1, y + 0.4, more, color=GREY)


@figure("p9-10-problem-two-ketones", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Skeletal formulas. Left, 4-methylpentan-2-one: CH3-CO-CH2-CH with two methyl groups. Right, 3,3-dimethylbutan-2-one: CH3-CO-C with three methyl groups.")
def twins(c):
    """fig:ktn-problem-two-ketones."""
    page(c, 1.9)
    a = ({"a": (0, 0), "b": (R3, 0.5), "o": (R3, 1.5, "O"), "e": (2 * R3, 0), "f": (3 * R3, 0.5), "g": (4 * R3, 0), "h": (3 * R3, 1.5)},
         [("a", "b", 1), ("b", "o", 2), ("b", "e", 1), ("e", "f", 1), ("f", "g", 1), ("f", "h", 1)])
    b = ({"a": (0, 0), "b": (R3, 0.5), "o": (R3, 1.5, "O"), "e": (2 * R3, 0), "f": (3 * R3, 0.5), "g": (2 * R3, -1.0), "h": (2.6 * R3, -0.75)},
         [("a", "b", 1), ("b", "o", 2), ("b", "e", 1), ("e", "f", 1), ("e", "g", 1), ("e", "h", 1)])
    sketch(c, 1.6, 2.0, *a, 1.0)
    sketch(c, 8.6, 2.3, *b, 1.0)
    words(c, 3.2, 0.5, "4-methylpentan-2-one")
    words(c, 10.2, 0.5, "3,3-dimethylbutan-2-one")


