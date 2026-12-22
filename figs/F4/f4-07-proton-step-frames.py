"""F4, Chapter 7, fig:arr-frames. The step of a proton in four frames. The moving figure uses the same places.

Lengths in picometres. 97 and 96 pm are the usual lengths of an O-H bond. The distance of the two oxygen atoms, 250 pm when
they meet, and the straight line are choices for the drawing.
"""

from _f4_arrows import PT
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 2.3
OA, OB, MEET, FAR = 97, 96, 250, 340
LONE = 26                                # a lone pair is drawn so far from the middle of its letter
WORDS = ("1. the two come near", "2. they meet", "3. the proton is between", "4. they part")


def places(t):
    """The place of the proton and of the second oxygen atom at the step t, from 0 to 3; the first oxygen atom is at 0."""
    if t <= 1:
        return OA, FAR - (FAR - MEET) * t
    if t <= 2:
        return OA + (MEET - OA - OB) * (t - 1), MEET
    d = MEET + (FAR - MEET) * (t - 2)
    return d - OB, d


def pairs(t):
    """The places of the two pairs: the old bond that ends as a lone pair, and the lone pair that ends as the new bond."""
    u = min(1.0, max(0.0, t - 1))
    d = places(t)[1]
    return OA / 2 + u * (LONE - OA / 2), d - LONE + u * (LONE - OB / 2)


@figure("f4-07-proton-step-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames of the hydroxide ion and the acid group, with the two pairs that change their place as coloured dots. The "
            "proton starts at the oxygen atom of the acid, stands between the two oxygen atoms and ends at the oxygen atom of the "
            "hydroxide ion. One pair is a lone pair at first and then the new bond; the other one is the old bond and then a lone pair.")
def proton_step_frames(c):
    page(c, FULL, H)
    k = 0.0096
    assert places(0) == (97, 340) and places(3) == (244, 340)
    c.segment((6.73, 0.2), (6.73, 5.5), color="light", width=0.8)
    c.segment((0.2, 2.82), (13.2, 2.82), color="light", width=0.8)
    for i, (t, words) in enumerate(zip((0, 1, 1.5, 3), WORDS, strict=True)):
        x0, y0 = 2.5 + 6.73 * (i % 2), 4.0 - 2.9 * (i // 2)

        def at(x, y, x0=x0, y0=y0):
            return x0 + k * x, y0 + k * y
        h, d = places(t)
        atoms = {"C": (-120, 0), "O2": (-180, 82), "Me": (-180, -82), "O": (0, 0), "H": (h, 0), "Ob": (d, 0), "Hb": (d + 60, -70)}

        def bond(a, b, shift=0.0, atoms=atoms, at=at):
            (ax, ay), (bx, by) = atoms[a], atoms[b]
            size = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
            u, v = (bx - ax) / size, (by - ay) / size
            c.segment(at(ax + 20 * u - shift * v, ay + 20 * v + shift * u), at(bx - 20 * u - shift * v, by - 20 * v + shift * u), width=0.8)
        bond("C", "O")
        bond("C", "Me")
        bond("C", "O2", 5)
        bond("C", "O2", -5)
        bond("Ob", "Hb")
        for name, sym in (("C", "C"), ("O2", "O"), ("Me", "C"), ("O", "O"), ("H", "H"), ("Ob", "O"), ("Hb", "H")):
            molecules._letters(c, at(*atoms[name]), sym, 3 if name == "Me" else 0, "left")

        def dots(p, turn, colour, r, at=at):
            q = at(*p)
            dx, dy = (0, 2.0 * PT) if turn else (2.0 * PT, 0)
            for s in (1, -1):
                c.point((q[0] + s * dx, q[1] + s * dy), color=colour, r=r)

        for y in (24, -24):
            dots((0, y), False, "ink", 0.85)
        dots((d, 24), False, "ink", 0.85)
        dots((-180, 106), False, "ink", 0.85)
        dots((-204, 82), True, "ink", 0.85)
        dots((d + 24, 4), True, "ink", 0.85)
        for x in pairs(t):
            dots((x, 0), True, "accent", 1.35)
        minus = at(d + 20, 42) if t < 1.4 else at(20, 42) if t > 1.6 else None
        if minus:
            c.label(minus, "-", pos="center")
        c.text((0.25 + 6.73 * (i % 2), y0 + 1.42), words, pos="right", gap=0, color="muted")
