"""B2, Chapter 5: the curved arrows of glycolysis. Each picture with two states computes the second state from the arrows of the first one."""

from _b2_05 import (ARROW, BOTH, FULL, GREY, INK, LOWER, NARROW, PG3, PEP, PHOSPHATE, RIGHT, State, WRONG,
                    atp, chain, curve, disc, figure, np, number, page, side, tint, words)

ACID = "#0F766E"


def dots(c, x, y, dx, dy, d=0.24):
    """A lone pair at the atom (x, y), in the direction (dx, dy)."""
    u = np.array([dx, dy]) / np.hypot(dx, dy)
    w = np.array([-u[1], u[0]]) * 0.055
    for s in (-1, 1):
        p = np.array([x, y]) + d * u + s * w
        c.circle(tuple(p), 0.03, fill=ARROW, color=ARROW, width=0.1)


def way(c, x0, x1, y, n=None):
    c.arrow((x0, y), (x1, y), color=INK, width=1.2)
    if n:
        number(c, (x0 + x1) / 2, y + 0.36, n)


@figure("b2-05-the-one-move", size=(NARROW, 1.75), kind="mechanism",
        alt="Left, X with a minus charge and a pair of electrons beside a C=O. One curved arrow goes from the pair to the carbon atom, another from the double bond to the oxygen atom. After it X is "
            "bound and the minus stands on O. Right, the way back: from the pair of O into the bond, and from the bond to X out to X.")
def one_move(c):
    page(c, NARROW, 1.75)
    at = {"X": (0, 0), "C": (1.25, 0), "O": (1.25, 1.05), "a": (1.95, -0.45), "b": (1.15, -0.75)}
    side_bonds = {("C", "a"): 1, ("C", "b"): 1}
    show = {"a": "", "b": ""}
    start = State(at, {("C", "O"): 2, **side_bonds}, {"X": -1})
    come = [(("lone", "X"), ("bond", "X", "C")), (("bond", "C", "O"), ("atom", "O"))]
    held = start.push(come, {"X": (0.3, 0)})
    go = [(("lone", "O"), ("bond", "O", "C")), (("bond", "C", "X"), ("atom", "X"))]
    free = held.push(go, {"X": (0, 0)})
    assert held.charge == {"O": -1} and free.charge == start.charge and free.bonds == start.bonds
    minus = {"X": (-0.22, 0.2), "O": (0.26, 0.18)}
    y = 1.9
    for x, s in ((0.7, start), (3.75, held), (7.0, held), (10.35, free)):
        s.draw(c, (x, y), show, charges=minus)
    start.arrows(c, come, (0.45, 0.5), (0.7, y), ends={(0, 1): (0.35, 0.08), (1, 0): (-0.08, 0), (1, 1): (-0.05, -0.02)})
    dots(c, 0.7, y, 1, 0.4)
    held.arrows(c, go, (-0.42, 0.42), (7.0, y), ends={(0, 0): (0.12, 0.0), (0, 1): (0.08, 0), (1, 1): (0.0, 0.1)})
    dots(c, 7.0 + 1.25, y + 1.05, 1, -0.1)
    way(c, 2.85, 3.65, y + 0.1)
    way(c, 9.1, 9.95, y + 0.1)
    c.segment((6.4, 0.3), (6.4, 4.2), color=GREY, width=0.7, dash="dashed")
    words(c, 3.1, 3.95, "a pair comes", RIGHT)
    words(c, 9.5, 3.95, "a partner leaves with its pair", RIGHT)
    words(c, 3.1, 0.45, "O takes a pair", GREY)
    words(c, 9.5, 0.45, "O gives it back", GREY)


def nucleotide(c, x, y, said):
    c.rounded_rect(x - 0.5, y - 0.27, x + 0.5, y + 0.27, 0.1, fill=tint(PHOSPHATE, 0.88), color=PHOSPHATE, width=1.0)
    words(c, x, y, said, PHOSPHATE)


@figure("b2-05-arrows-step-one", size=(FULL, 2.25), kind="mechanism",
        alt="Above, carbon 6 with O and H, a base B, a purple disc for the last phosphate group and an O that binds it to ADP. Three arrows: from B to H, from the bond O to H to the purple disc, from "
            "the bond between the disc and the O of ADP to this O. Below, the purple disc sits on the O of carbon 6, B has the H, and the O of ADP has a minus charge.")
def step_one(c):
    page(c, FULL, 2.25)
    at = {"C6": (0, 0), "O6": (1.05, 0), "H": (1.05, 0.95), "B": (-0.35, 1.25), "P": (3.35, 0), "O3": (4.45, 0), "N": (5.3, 0)}
    show = {"C6": "@6", "O6": "O", "O3": "O", "P": "#", "N": ""}
    a = State(at, {("C6", "O6"): 1, ("O6", "H"): 1, ("P", "O3"): 1, ("O3", "N"): 1}, {"B": -1})
    push = [(("lone", "B"), ("bond", "B", "H")), (("bond", "O6", "H"), ("bond", "O6", "P")), (("bond", "P", "O3"), ("atom", "O3"))]
    b = a.push(push, {"H": (0.35, 1.25), "P": (2.1, 0)})
    assert b.charge == {"O3": -1} and b.bonds[frozenset(("O6", "P"))] == 1 and frozenset(("P", "O3")) not in b.bonds
    x, y, z = 1.5, 3.7, 1.0
    a.draw(c, (x, y), show, charges={"B": (-0.24, 0.2)})
    a.arrows(c, push, (0.32, 0.55, 0.42), (x, y), show, ends={(0, 1): (0.3, 0), (1, 1): (0.9, 0.18), (1, 0): (0.06, 0.0), (2, 1): (0.05, 0.1)})
    dots(c, x - 0.35, y + 1.25, 1, 0)
    nucleotide(c, x + 5.75, y, "ADP")
    b.draw(c, (x, z), show, charges={"O3": (-0.24, 0.2)})
    nucleotide(c, x + 5.75, z, "ADP")
    c.arrow((x + 2.9, 2.85), (x + 2.9, 2.0), color=INK, width=1.2)
    number(c, x + 3.3, 2.42, 1)
    words(c, 8.9, y + 0.25, "this P$-$O bond opens", WRONG, pos="right")
    words(c, 8.9, z + 0.22, "one P$-$O bond broken,", WRONG, pos="right")
    words(c, 8.9, z - 0.25, "one P$-$O bond made", RIGHT, pos="right")
    c.segment((x + 1.05 + 0.2, z), (x + 2.1 - 0.19, z), color=RIGHT, width=2.4)


@figure("b2-05-move-the-carbonyl", size=(FULL, 1.85), kind="mechanism",
        alt="Three states of the upper two carbon atoms. Left C=O on carbon 1, OH on carbon 2; the base B takes the H of carbon 2, its pair makes a C=C, and the pair of the C=O takes an H from the "
            "acid A. Middle: C=C with an OH on both carbon atoms. Right: carbon 1 has two H and an OH, carbon 2 a C=O.")
def move_carbonyl(c):
    page(c, FULL, 1.85)
    at = {"C1": (0, 1.2), "C2": (0, 0), "r": (0, -0.85), "Hx": (-0.05, 1.9), "O1": (1.0, 1.2), "O2": (1.0, 0), "h": (1.65, 0), "Ha": (1.75, 1.2), "A": (2.35, 0.6), "H": (-0.8, 0), "B": (-1.35, 0.7)}
    show = {"C1": "@1", "C2": "@2", "r": "", "Hx": "H", "h": "H", "Ha": "H"}
    one = State(at, {("C1", "C2"): 1, ("C2", "r"): 1, ("C1", "Hx"): 1, ("C1", "O1"): 2, ("C2", "O2"): 1, ("O2", "h"): 1, ("C2", "H"): 1, ("A", "Ha"): 1}, {"B": -1})
    first = [(("lone", "B"), ("bond", "B", "H")), (("bond", "C2", "H"), ("bond", "C2", "C1")), (("bond", "C1", "O1"), ("bond", "O1", "Ha")), (("bond", "Ha", "A"), ("atom", "A"))]
    two = one.push(first, {"H": (-1.0, 1.25)})
    second = [(("lone", "A"), ("bond", "A", "h")), (("bond", "O2", "h"), ("bond", "O2", "C2")), (("bond", "C1", "C2"), ("bond", "C1", "H")), (("bond", "H", "B"), ("atom", "B"))]
    three = two.push(second, {"H": (-0.8, 1.2)})
    assert two.charge == {"A": -1} and three.charge == {"B": -1}
    assert two.bonds[frozenset(("C1", "C2"))] == 2 and three.bonds[frozenset(("C2", "O2"))] == 2 and three.bonds[frozenset(("C1", "O1"))] == 1
    y, xs, minus = 1.75, (1.8, 6.35, 10.95), {"B": (-0.2, 0.22), "A": (0.24, 0.2)}
    for x, s in zip(xs, (one, two, three), strict=True):
        s.draw(c, (x, y), show, charges=minus)
    one.arrows(c, first, (-0.3, 0.35, 0.42, 0.25), (xs[0], y), show, ends={(1, 1): (-0.08, 0), (2, 1): (0.12, 0.05), (0, 1): (0.05, 0.0)})
    two.arrows(c, second, (0.25, 0.42, 0.3, 0.3), (xs[1], y), show, ends={(2, 0): (-0.08, 0)})
    way(c, 4.35, 4.85, y - 0.55)
    way(c, 8.9, 9.4, y - 0.55)
    for x, s in zip(xs, ("aldehyde", "enediol", "ketone"), strict=True):
        words(c, x + 0.3, 0.3, s, GREY)


def cut_state():
    at = {f"C{k}": (0, 0.88 * (6 - k)) for k in range(1, 7)}
    at |= {"O2": (1.0, 0.88 * 4), "O4": (1.0, 0.88 * 2), "H": (1.7, 0.88 * 2), "B": (2.75, 0.88 * 2 + 0.35)}
    bonds = {(f"C{k}", f"C{k + 1}"): 1 for k in range(1, 6)} | {("C2", "O2"): 2, ("C4", "O4"): 1, ("O4", "H"): 1}
    return State(at, bonds, {"B": -1})


CUT = [(("lone", "B"), ("bond", "B", "H")), (("bond", "O4", "H"), ("bond", "O4", "C4")), (("bond", "C3", "C4"), ("bond", "C3", "C2")), (("bond", "C2", "O2"), ("atom", "O2"))]


def hangers(c, s, o, rows=(1, 2, 3, 4, 5, 6)):
    groups = {1: ("H2", "OP"), 3: ("HO", "H"), 4: ("H", ""), 5: ("H", "OH"), 6: ("H2", "OP")}
    for k, (left, right) in groups.items():
        if k in rows:
            x, y = s.at[f"C{k}"] + o
            side(c, x, y, left, -1)
            if right:
                side(c, x, y, right, 1)


NAMES = {f"C{k}": f"@{k}" for k in range(1, 7)}


@figure("b2-05-arrows-of-the-cut", size=(FULL, 2.6), kind="mechanism",
        alt="Left the chain of six with four arrows: from the base B to the H on the O of carbon 4, from the O to H bond into the bond between O and carbon 4, from the bond between carbon 3 and 4 into the bond "
            "between carbon 2 and 3, and from the C=O of carbon 2 to its O. Right two pieces: carbon 1, 2, 3 with a C=C and an O with a minus charge, and carbon 4, 5, 6 with a C=O.")
def the_cut(c):
    page(c, FULL, 2.6)
    s, o = cut_state(), np.array((1.6, 1.3))
    drop = 0.55
    end = s.push(CUT, {**{f"C{k}": s.at[f"C{k}"] + (0, 0.1) for k in (1, 2, 3)}, "O2": s.at["O2"] + (0, 0.1), **{f"C{k}": s.at[f"C{k}"] - (0, drop) for k in (4, 5, 6)},
                       "O4": s.at["O4"] - (0, drop), "H": (2.3, 1.76), "B": (3.0, 1.76)})
    assert end.charge == {"O2": -1} and frozenset(("C3", "C4")) not in end.bonds and end.bonds[frozenset(("C2", "C3"))] == 2 and end.bonds[frozenset(("C4", "O4"))] == 2
    s.draw(c, o, NAMES, charges={"B": (0.2, 0.22)})
    hangers(c, s, o)
    s.arrows(c, CUT, (-0.2, 0.42, 0.42, 0.42), o, NAMES, ends={(0, 1): (-0.1, 0.05), (2, 0): (0.06, 0), (2, 1): (0.08, 0), (1, 1): (0.05, 0.0)})
    dots(c, *(s.at["B"] + o), -1, -0.1)
    q = np.array((8.6, 1.3))
    end.draw(c, q, NAMES, charges={"O2": (0.24, 0.2)})
    hangers(c, end, q)
    way(c, 5.55, 6.55, 3.3, 4)
    words(c, 10.75, 5.0, "enolate,", GREY, pos="right")
    words(c, 10.75, 4.6, "soon a ketone", GREY, pos="right")
    words(c, 10.75, 1.5, "aldehyde", GREY, pos="right")
    words(c, 2.0, 0.35, "fructose 1,6-bisphosphate", GREY)


@figure("b2-05-aldolase-lysine", size=(NARROW, 1.75), kind="mechanism",
        alt="Twice the same move on carbon 2, 3 and 4. Left with a C=O on carbon 2: after the move the O has a minus charge. Right with C=N and a plus charge on carbon 2, bound to the enzyme: after the move "
            "N has no charge.")
def lysine(c):
    page(c, NARROW, 1.75)
    y = 1.0
    for x, atom, plus in ((0.55, "O", 0), (6.95, "N", 1)):
        at = {"C2": (0, 1.9), "C3": (0, 0.95), "C4": (0, 0), "O4": (0.95, 0), "Z": (0.95, 1.9)} | ({"E": (1.55, 2.45), "Hn": (1.55, 1.5)} if plus else {})
        bonds = {("C2", "C3"): 1, ("C3", "C4"): 1, ("C4", "O4"): 1, ("C2", "Z"): 2} | ({("Z", "E"): 1, ("Z", "Hn"): 1} if plus else {})
        a = State(at, bonds, {"O4": -1, "Z": plus})
        push = [(("lone", "O4"), ("bond", "O4", "C4")), (("bond", "C3", "C4"), ("bond", "C3", "C2")), (("bond", "C2", "Z"), ("atom", "Z"))]
        b = a.push(push, {"C4": (0, -0.2), "O4": (0.95, -0.2)})
        assert b.charge.get("Z", 0) == plus - 1 and b.charge.get("O4", 0) == 0
        show = {"C2": "@2", "C3": "@3", "C4": "@4", "O4": "O", "Z": atom, "E": "", "Hn": "H"}
        signs = {"O4": (0.24, 0.2), "Z": (0.05, 0.32) if plus else (0.24, 0.2)}
        a.draw(c, (x, y), show, charges=signs)
        a.arrows(c, push, (0.35, 0.4, -0.38), (x, y), show, ends={(1, 0): (0.06, 0), (1, 1): (0.06, 0), (2, 1): (-0.04, -0.12), (2, 0): (0, -0.08)})
        z = x + (3.4 if plus else 3.2)
        b.draw(c, (z, y), show, charges=signs)
        way(c, x + (2.15 if plus else 1.55), x + (2.85 if plus else 2.45), y + 0.95)
        if plus:
            for u in (x, z):
                words(c, u + 1.65, y + 2.65, "enzyme", GREY)
            words(c, z + 1.35, y + 0.95, "no charge", RIGHT, pos="right")
        else:
            words(c, z + 0.5, y + 2.65, "a new minus on O", WRONG)
    c.segment((6.05, 0.2), (6.05, 4.2), color=GREY, width=0.7, dash="dashed")


@figure("b2-05-sulfur-holds-it", size=(FULL, 3.3), kind="mechanism",
        alt="Four fields. 1: B takes the H of SH, the pair goes from S to the carbon of the aldehyde, and the C=O pair to O. 2: O gives its pair back and an H with its pair goes to NAD plus. 3: an O of a free "
            "phosphate attacks the carbon and the C=O pair goes to O. 4: O gives its pair back, the bond to S opens, and S takes the H of B.")
def sulfur(c):
    page(c, FULL, 3.3)
    at = {"B": (0.45, 0.35), "Hs": (0.62, 1.05), "S": (1.2, 1.5), "C": (2.75, 1.5), "O": (2.75, 2.45), "R": (3.7, 1.5), "Hc": (2.75, 0.75), "N": (4.0, 0.35)}
    show = {"R": "R", "Hs": "H", "Hc": "H", "N": r"NAD"}
    one = State(at, {("S", "Hs"): 1, ("C", "O"): 2, ("C", "R"): 1, ("C", "Hc"): 1}, {"B": -1, "N": 1})
    p1 = [(("lone", "B"), ("bond", "B", "Hs")), (("bond", "S", "Hs"), ("bond", "S", "C")), (("bond", "C", "O"), ("atom", "O"))]
    two = one.push(p1, {"S": (1.75, 1.5), "Hs": (0.5, 0.95)})
    p2 = [(("lone", "O"), ("bond", "O", "C")), (("bond", "C", "Hc"), ("bond", "Hc", "N"))]
    three = two.push(p2, {"Hc": (4.0, 0.95)})
    assert one.total() == two.total() == three.total() == 0 and three.charge == {}
    three = State({k: v for k, v in three.at.items() if k not in ("N", "Hc")} | {"Op": (2.75, 0.2), "P": (3.65, 0.2)},
                  {tuple(k): v for k, v in three.bonds.items() if "Hc" not in k} | {("Op", "P"): 1}, {"Op": -1})
    p3 = [(("lone", "Op"), ("bond", "Op", "C")), (("bond", "C", "O"), ("atom", "O"))]
    four = three.push(p3, {"Op": (2.75, 0.5), "P": (3.65, 0.5)})
    p4 = [(("lone", "O"), ("bond", "O", "C")), (("bond", "C", "S"), ("bond", "S", "Hs")), (("bond", "B", "Hs"), ("atom", "B"))]
    end = four.push(p4)
    assert four.charge == {"O": -1} and end.charge == {"B": -1} and end.bonds[frozenset(("C", "O"))] == 2 and end.bonds[frozenset(("S", "Hs"))] == 1
    show |= {"Op": "O", "P": "#"}
    signs = {"B": (-0.2, 0.22), "O": (0.24, 0.2), "N": (0.5, 0.18), "Op": (-0.24, -0.16)}
    plans = [(one, p1, (0.22, 0.35, 0.42), {(1, 1): (0.45, 0.05), (2, 1): (-0.05, 0.0), (2, 0): (-0.05, 0)}, "the sulfur attacks"),
             (two, p2, (-0.42, 0.25), {(0, 0): (0.1, 0), (0, 1): (0.07, 0), (1, 1): (0.15, 0.0)}, "two electrons go to NAD$^+$"),
             (three, p3, (0.3, 0.42), {(0, 1): (-0.05, 0.25), (2, 0): (-0.05, 0), (1, 0): (-0.05, 0)}, "a phosphate attacks"),
             (four, p4, (-0.42, 0.45, 0.3), {(0, 0): (0.1, 0), (0, 1): (0.07, 0)}, "the sulfur leaves")]
    for k, (s, push, rises, ends, said) in enumerate(plans):
        o = np.array((0.25 + 6.85 * (k % 2), 4.75 if k < 2 else 0.5))
        c.rounded_rect(o[0], o[1] - 0.1, o[0] + 1.5 if k in (0,) else o[0] + 2.05, o[1] + 2.05, 0.2, fill=LOWER, color=LOWER, width=0.5)
        s.draw(c, o, show, charges=signs)
        s.arrows(c, push, rises, o, show, ends=ends)
        number(c, o[0] + 0.1, o[1] + 3.1, k + 1, ACID)
        words(c, o[0] + 0.45, o[1] + 3.1, said, ACID, pos="right")
        words(c, o[0] + 1.0, o[1] - 0.32, "enzyme", GREY)


@figure("b2-05-pay-day-one", size=(FULL, 1.75), kind="mechanism",
        alt="Left a chain of three with two purple discs. An O of ADP sends an arrow to the disc on the acid end, and the bond between this disc and the acid gives its pair to the O of the acid. Right the chain "
            "has an acid group with a minus charge, the other disc is still at the lower end, and an ATP stands beside it.")
def pay_day(c):
    page(c, FULL, 1.75)
    at = {"C3": (0, 1.9), "C2": (0, 0.95), "C1": (0, 0), "Oa": (-0.95, 1.9), "Ob": (1.0, 1.9), "P": (1.95, 1.9), "Od": (3.45, 1.9), "N": (4.0, 1.9)}
    show = {"C3": "@" + BOTH[0], "C2": "@" + BOTH[1], "C1": "@" + BOTH[2], "P": "#", "N": "", "Oa": "O", "Ob": "O", "Od": "O"}
    a = State(at, {("C3", "C2"): 1, ("C2", "C1"): 1, ("C3", "Oa"): 2, ("C3", "Ob"): 1, ("Ob", "P"): 1, ("Od", "N"): 1}, {"Od": -1})
    push = [(("lone", "Od"), ("bond", "Od", "P")), (("bond", "P", "Ob"), ("atom", "Ob"))]
    b = a.push(push, {"P": (4.2, 1.9), "Od": (5.1, 1.9), "N": (5.6, 1.9)})
    assert b.charge == {"Ob": -1} and frozenset(("P", "Ob")) not in b.bonds
    x, z, y = 1.5, 8.1, 0.95
    signs = {"Od": (0.05, 0.32), "Ob": (0.24, 0.2)}
    for u, s, n in ((x, a, 4.45), (z, b, None)):
        rest = s if n else State({k: v for k, v in s.at.items() if k not in ("P", "Od", "N")}, {tuple(k): v for k, v in s.bonds.items() if not {"P", "N"} & set(k)}, s.charge)
        rest.draw(c, (u, y), show, charges=signs)
        for k, left, right in (("C2", "H", "OH"), ("C1", "H2", "OP")):
            side(c, u, y + s.at[k][1], left, -1, wide=True)
            side(c, u, y + s.at[k][1], right, 1, wide=True)
        for k in (0, 1, 2):
            disc(c, u, y + (1.9, 0.95, 0)[k], BOTH[k])
    a.arrows(c, push, (0.45, 0.42), (x, y), show, ends={(0, 1): (-0.5, -0.08), (1, 0): (0.1, -0.05), (1, 1): (0.06, -0.12)})
    nucleotide(c, x + 4.5, y + 1.9, "ADP")
    way(c, 5.6, 6.5, y + 0.75, 7)
    atp(c, 11.9, y + 1.75, 0.36, "ATP")
    words(c, 11.9, y + 0.3, "the other phosphate", GREY)
    words(c, 11.9, y - 0.1, "stays on the chain", GREY)


@figure("b2-05-water-leaves", size=(FULL, 1.75), kind="mechanism",
        alt="Three chains of three. First with the phosphate at the lowest carbon atom. After step 8 the phosphate is on the middle carbon atom. A base B takes the H of the middle carbon atom, its pair makes a "
            "C=C to the lowest carbon atom, and the OH there leaves with an H of the acid A. After step 9 the chain has a C=C with the phosphate on it, and a water molecule stands beside it.")
def water_leaves(c):
    page(c, FULL, 1.75)
    y, s = 1.0, 0.95
    chain(c, 1.45, y + 2 * s, PG3, s)
    way(c, 2.95, 3.75, y + s, 8)
    at = {"C3": (0, 2 * s), "C2": (0, s), "C1": (0, 0), "H": (-0.8, s), "B": (-1.3, 0.2), "O": (1.05, 0), "Ha": (1.7, 0), "A": (2.3, 0.45)}
    show = {"C3": "@" + BOTH[0], "C2": "@" + BOTH[1], "C1": "@" + BOTH[2], "O": "OH", "Ha": "H"}
    a = State(at, {("C3", "C2"): 1, ("C2", "C1"): 1, ("C2", "H"): 1, ("C1", "O"): 1, ("A", "Ha"): 1}, {"B": -1})
    push = [(("lone", "B"), ("bond", "B", "H")), (("bond", "C2", "H"), ("bond", "C2", "C1")), (("bond", "C1", "O"), ("bond", "O", "Ha")), (("bond", "Ha", "A"), ("atom", "A"))]
    b = a.push(push)
    assert b.charge == {"A": -1} and b.bonds[frozenset(("C1", "C2"))] == 2 and frozenset(("C1", "O")) not in b.bonds
    assert PEP[1][3] == 2
    x = 5.8
    a.draw(c, (x, y), show, charges={"B": (-0.2, 0.22)})
    side(c, x, y + 2 * s, "=O", -1, wide=True)
    side(c, x, y + 2 * s, "O-", 1, wide=True)
    side(c, x, y + s, "OP", 1, wide=True)
    side(c, x, y, "H2", -1, wide=True)
    for k in (0, 1, 2):
        disc(c, x, y + s * (2 - k), BOTH[k])
    a.arrows(c, push, (0.3, -0.35, -0.42, -0.25), (x, y), show, ends={(1, 1): (-0.08, 0)})
    way(c, 8.55, 9.35, y + s, 9)
    chain(c, 11.0, y + 2 * s, PEP, s)
    words(c, 12.7, y, r"$\mathrm{H_2O}$", "#1D4ED8")
    c.arrow((11.5, y), (12.3, y), color="#1D4ED8", width=1.0)


@figure("b2-05-problem-one-wrong-arrow", size=(NARROW, 2.3), kind="mechanism",
        alt="The chain of six with a base B and four arrows with numbers. 1 goes from B to the H on the O of carbon 4. 2 goes from the bond between this O and H to the bond between O and carbon 4. 3 goes from the "
            "C=O of carbon 2 to the bond between carbon 3 and carbon 4. 4 goes from the C=O of carbon 2 to its O.")
def wrong_arrow(c):
    page(c, NARROW, 2.3)
    s, o = cut_state(), np.array((4.6, 0.8))
    s.draw(c, o, NAMES, charges={"B": (0.2, 0.22)})
    hangers(c, s, o)
    right = [CUT[0], CUT[1], CUT[3]]
    s.push(CUT)
    s.arrows(c, right, (-0.2, 0.42, 0.42), o, NAMES, ends={(0, 1): (-0.1, 0.05), (1, 1): (0.05, 0.0)})
    dots(c, *(s.at["B"] + o), -1, -0.1)
    p, q = (s.at["C2"] + s.at["O2"]) / 2 + o + (0, -0.1), (s.at["C3"] + s.at["C4"]) / 2 + o + (0.08, 0)
    curve(c, p, q, -0.35)
    for n, xy in ((1, (2.35, 2.45)), (2, (1.1, 2.35)), (3, (-0.33, 3.1)), (4, (0.6, 4.15))):
        words(c, *(np.array(xy) + o), str(n), ARROW)
