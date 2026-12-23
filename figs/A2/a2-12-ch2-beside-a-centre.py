"""A2, Chapter 12, fig:hnd-beside. (S)-2-Bromobutane seen from the CH2 group to the centre, in the three staggered positions. The order of the groups
round each carbon atom comes from the places of the record. The moving twin is interactive/ch2-beside-a-centre."""

from _a2_12 import FULL, GREY, PROTON, figure, letter, math, mole, np, page, record, tint, unit, words

HA, HB = PROTON, "#B45309"
NAMES = {"Ha": (r"H$_\mathrm{a}$", HA), "Hb": (r"H$_\mathrm{b}$", HB), "Me": ("CH$_3$", "ink"), "Br": ("Br", GREY), "CH3": ("CH$_3$", GREY), "H": ("H", GREY)}


def clock(mol, xyz, middle, other, seen_from):
    """The neighbours of `middle` without `other`, in the order of the clock for an eye at the side `seen_from` of the bond."""
    full = mole.solid(mol)[0]
    toward = unit(xyz[middle] - xyz[other]) * (1 if seen_from == middle else -1)      # points to the eye
    u = unit(np.cross(toward, (0.3, 0.5, 0.8)))
    v = np.cross(toward, u)
    turn = lambda j: -math.degrees(math.atan2(np.dot(xyz[j] - xyz[middle], v), np.dot(xyz[j] - xyz[middle], u))) % 360
    return sorted((j for j in full._near(middle) if j != other), key=turn)


def order():
    """The groups with the clock, the front ones from the chain CH3 on and the back ones from Br on."""
    mol = record("2-bromobutane-s")
    assert letter(mol, 2) == "S"
    xyz = np.array(mole.solid(mol)[1])
    front, back = clock(mol, xyz, 3, 1, 3), clock(mol, xyz, 1, 3, 3)
    front, back = front[front.index(4):] + front[: front.index(4)], back[back.index(2):] + back[: back.index(2)]
    return ["Me", "Ha", "Hb"], [{2: "Br", 0: "CH3"}.get(j, "H") for j in back]


@figure("a2-12-ch2-beside-a-centre", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three projections along the same bond. The centre behind has Br, CH3 and H and does not move. The group in front has CH3, H a and H b and turns by 120 degrees each time. The gap "
            "between Br and CH3 of the centre is shaded. In it stand first H a, then H b, then CH3, and each time the CH3 group of the front stands in another gap.")
def beside(c):
    page(c, FULL, 2.3)
    front, back = order()
    way = lambda a: np.array([math.sin(math.radians(a)), math.cos(math.radians(a))])
    base = {name: 60 + 120 * k for k, name in enumerate(back)}                         # the places behind, with the clock
    gap = (base["Br"] + (60 if (base["CH3"] - base["Br"]) % 360 == 120 else -60)) % 360   # the middle of the gap between Br and CH3
    r = 0.95
    for k, who in enumerate(("Ha", "Hb", "Me")):
        o = np.array([2.25 + 4.48 * k, 3.65])
        fan = [tuple(o), *(tuple(o + 1.95 * way(gap + t)) for t in np.linspace(-48, 48, 25))]
        c.path(fan, closed=True, fill=tint("#F2C230", 0.65), color=None, layer=0)
        for name, a in base.items():
            c.segment(tuple(o + r * way(a)), tuple(o + 1.5 * way(a)), color=GREY, width=1.6)
            words(c, *(o + 1.82 * way(a)), NAMES[name][0], "mutedtext")
        c.circle(tuple(o), r, color="ink", fill="white", width=1.2)
        start = gap - 120 * front.index(who)
        for j, name in enumerate(front):
            a = start + 120 * j
            c.segment(tuple(o), tuple(o + 1.38 * way(a)), color=NAMES[name][1], width=2.0)
            words(c, *(o + (1.8 if name == "Me" else 1.7) * way(a)), *NAMES[name])
            if name == "Me":
                here = a % 360
        near = [n for n, a in base.items() if min((a - here) % 360, (here - a) % 360) < 61]
        words(c, o[0], 1.0, f"in the gap: {NAMES[who][0]}")
        if who != "Me":
            words(c, o[0], 0.5, f"front CH$_3$: between {near[0]} and {near[1]}".replace("CH3", "CH$_3$"), "mutedtext")
