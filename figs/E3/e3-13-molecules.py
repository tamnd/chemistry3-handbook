"""E3, Chapter 13, Sections 3 and 4: three acids that keep a food, sugar and three sweeteners, the sweetness on a scale, aflatoxin B1."""

from _e3_13 import (
    ACID,
    BACK,
    COMPUTED,
    FULL,
    GREY,
    GUARD,
    HEAT,
    INK,
    SMALL,
    SUGAR,
    dashed,
    drawn,
    figure,
    lines,
    math,
    page,
    ring,
    sk,
    spot,
    tint,
    way,
    words,
)
from _e3_05 import record

# sucralose: the atoms of the record of sucrose in the same order; three OH became Cl, and the ring carbon with the Cl is turned over
SUCRALOSE = "ClC[C@H]1O[C@@](CCl)(O[C@H]2O[C@H](CO)[C@H](Cl)[C@H](O)[C@H]2O)[C@@H](O)[C@@H]1O"
CHLORINE = (0, 6, 14)
# the ion of acesulfame K: a ring of six with O, S and N in a row
ACESULFAME = "CC1=CC(=O)[N-]S(=O)(=O)O1"
H = math.sqrt(3) / 2
ACE_XY = [(-2 * H, -1.0), (-H, -0.5), (-H, 0.5), (0.0, 1.0), (0.0, 2.0), (H, 0.5), (H, -0.5), (H + 0.5, -0.5 - H), (H + 1.0, -0.5), (0.0, -1.0)]
# how many times as sweet as sugar, from the food office of the United States; two numbers are a range
SWEET = (("steviol glycosides", (200, 400)), ("aspartame", (200,)), ("acesulfame K", (200,)), ("saccharin", (200, 700)), ("sucralose", (600,)),
         ("thaumatin", (2000, 3000)), ("neotame", (7000, 13000)), ("advantame", (20000,)))


@figure("e3-13-acids-that-keep", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Three skeletal formulas. Benzoic acid, a ring of six with an acid group, pKa 4.20. Sorbic acid, a chain with two double bonds and an acid "
            "group, pKa 4.76. Propionic acid, a chain of three with an acid group, pKa 4.88. The acid groups are marked in one "
            "colour, and the rest is named loves oil.")
def acids(c):
    page(c, FULL, 2.5)
    for x, name, title, number, pk in ((2.0, "benzoic-acid", "benzoic acid", "E210", "4.20"), (6.9, "sorbic-acid", "sorbic acid", "E200", "4.76"), (11.6, "propanoic-acid", "propionic acid", "E280", "4.88")):
        at = sk(c, name, x, 3.75, bond=0.72)
        mol = record(name)
        k = next(i for i, a in enumerate(mol.atoms) if a.symbol == "C" and sum(1 for j in mol._near(i) if mol.atoms[j].symbol == "O") == 2)
        near = [at(j) for j in mol._near(k) if mol.atoms[j].symbol == "O"] + [at(k)]
        spot(c, (sum(p[0] for p in near) / 3, sum(p[1] for p in near) / 3), ACID, 0.85, 0.85)
        words(c, x, 1.65, rf"\textbf{{{title}}}, {number}")
        c.text((x, 1.05), rf"$\mathrm{{p}}K_\mathrm{{a}} = {pk}$", pos="center", gap=0)
    c.circle((3.4, 0.35), 0.16, fill=tint(ACID, 0.7), color=ACID, width=0.8)
    words(c, 3.7, 0.35, "the end that gives the proton away", pos="right", color=GREY)


@figure("e3-13-sweet-molecules", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="Four skeletal formulas in two rows. Sucrose, two rings joined by an oxygen, with eight OH groups. Sucralose, the same skeleton with "
            "three chlorine atoms, each in a ring of colour. Aspartame, a ring of six and a chain with two amino acids, an ester and an "
            "acid. The ion of acesulfame K, one small ring with nitrogen and sulfur, beside a potassium ion.")
def sweet(c):
    page(c, FULL, 3.4)
    b = 0.6
    sk(c, "sucrose", 3.4, 6.55, bond=b)
    rec = record("sucrose")
    at = drawn(c, SUCRALOSE, rec.xy, 10.1, 6.55, bond=b)
    for k in CHLORINE:
        ring(c, at(k), GUARD, 0.3, 1.6)
    words(c, 3.4, 4.65, r"\textbf{sugar} (sucrose)")
    words(c, 10.1, 4.65, r"\textbf{sucralose}")
    sk(c, "aspartame", 3.4, 2.45, bond=b)
    words(c, 5.0, 0.35, r"\textbf{aspartame}")
    drawn(c, ACESULFAME, ACE_XY, 10.1, 2.45, bond=b)
    c.text((12.1, 2.45), r"$\mathrm{K^+}$", pos="center", gap=0)
    words(c, 10.1, 0.35, r"\textbf{acesulfame K}")


@figure("e3-13-sweetness-against-mass", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A scale of mass from 0.1 milligram to 100 gram, with equal steps for factors of ten. Sugar stands at 10 gram. Steviol glycosides 25 to 50 "
            "milligram, aspartame and acesulfame K 50, saccharin 14 to 50, sucralose 17, thaumatin 3.3 to 5, neotame 0.8 to 1.4, "
            "advantame 0.5 milligram.")
def mass(c):
    page(c, FULL, 3.1)
    x0, x1, y0, y1 = 3.9, 12.9, 1.4, 7.4

    def at(mg):
        return x0 + (x1 - x0) * (math.log10(mg) + 1) / 6

    for k, name in zip(range(-1, 6), ("0.1 mg", "1 mg", "10 mg", "100 mg", "1 g", "10 g", "100 g"), strict=True):
        c.segment((at(10.0**k), y0), (at(10.0**k), y1), color=tint(GREY, 0.7), width=0.6)
        words(c, at(10.0**k), y0 - 0.35, name, size=SMALL)
    c.segment((x0, y0), (x1, y0), color=INK, width=1.0)
    words(c, (x0 + x1) / 2, 0.45, "mass that is as sweet as 10 g of sugar")
    table = (("sugar", (1,)), *SWEET)
    for k, (name, factor) in enumerate(table):
        y = y1 - 0.35 - 0.66 * k
        color = SUGAR if k == 0 else COMPUTED
        words(c, x0 - 0.25, y, name, pos="left", color=color)
        ends = [at(10000 / f) for f in factor]
        dashed(c, (x0, y), (min(ends) - 0.15, y), color=tint(GREY, 0.5), width=0.6)
        if len(ends) == 2:
            c.segment((ends[1], y), (ends[0], y), color=color, width=5.0)
        else:
            c.circle((ends[0], y), 0.14, fill=color, color=color)


@figure("e3-13-aflatoxin-molecule", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="The skeletal formula of aflatoxin B1: two rings of five with one oxygen each on the right, a benzene ring in the middle, a ring of six with "
            "an oxygen atom and a C=O group, and a ring of five with a C=O group on the left. A coloured field marks the C=C double "
            "bond of the outer ring on the right.")
def aflatoxin(c):
    page(c, FULL, 3.0)
    mol = record("aflatoxin-b1")
    at = drawn(c, "COc1cc2O[C@H]3OC=C[C@H]3c2c2oc(=O)c3C(=O)CCc3c12", mol.xy, 6.4, 3.8, bond=0.95)
    c.segment(at(8), at(9), color=tint(HEAT, 0.65), width=16.0, layer=BACK)
    lines(c, 11.0, 6.95, ["the double bond that", "the liver attacks"], color=HEAT)
    u, v = (at(8)[0] + at(9)[0]) / 2, (at(8)[1] + at(9)[1]) / 2
    way(c, (11.1, 6.2), (u + 0.08, v + 0.4), color=HEAT)


