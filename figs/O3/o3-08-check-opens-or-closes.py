"""O3, Chapter 8, fig:kie-check-opens. Four changes at a carbon atom, with letters and without the answers."""

from _o3_08 import FULL, HEAVY, IN, OUT, atom, bond, figure, frame, letter, page, tint
def flat(c, x, y, top, rest, plus=False):
    """A carbon atom with three neighbours: a double bond to `top` or a plus."""
    m = (x, y)
    c.circle(m, 0.3, fill=tint(HEAVY, 0.75), color=HEAVY, width=1.0)
    if top:
        for s in (-0.06, 0.06):
            c.segment((x + s, y + 0.34), (x + s, y + 0.98), color="ink", width=1.1)
        atom(c, (x, y + 1.24), top)
    if plus:
        c.text((x + 0.32, y + 0.38), "$+$")
    atom(c, m, "C")
    for s, t in zip((-1, 1), rest, strict=True):
        q = (x + s * 0.85, y - 0.6)
        atom(c, q, t)
        bond(c, m, q, a=0.32, b=0.24)


def full(c, x, y, top, partner, ink, rest):
    """A carbon atom with four neighbours."""
    m = (x, y)
    c.circle(m, 0.3, fill=tint(HEAVY, 0.75), color=HEAVY, width=1.0)
    atom(c, m, "C")
    for q, t, kind, col in (((x, y + 1.15), top, "plain", "ink"), ((x + 1.05, y + 0.15), partner, "plain", ink), ((x - 0.85, y - 0.6), rest[0], "plain", "ink"),
                            ((x + 0.45, y - 0.9), rest[1], "front", "ink")):
        atom(c, q, t, col)
        bond(c, m, q, kind, 0.32, 0.26 if len(t) < 3 else 0.42)


@figure("o3-08-check-opens-or-closes", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Four changes. A: a carbon atom with a double bond to oxygen takes a nitrogen partner as its fourth neighbour. B: a carbon atom with four "
            "neighbours loses X and has a plus. C: a carbon atom with a double bond to oxygen takes an oxygen partner. D: a carbon atom with four "
            "neighbours loses OR and has a plus.")
def check_opens(c):
    page(c, FULL, 2.8)
    for k, t in enumerate("ABCD"):
        x, y = 0.1 + 6.75 * (k % 2), 3.65 - 3.5 * (k // 2)
        frame(c, x, y, x + 6.5, y + 3.3)
        letter(c, x + 0.38, y + 2.92, t)
        c.arrow((x + 2.75, y + 1.4), (x + 3.85, y + 1.4), width=1.1)
        if t in "AC":
            who = "N" if t == "A" else "O"
            flat(c, x + 1.45, y + 1.35, "O", ("R", "H"))
            c.text((x + 3.3, y + 1.4), "$+\\,\\mathrm{" + who + "}$", pos="above", color=IN, gap=4)
            full(c, x + 4.9, y + 1.4, "O", who, IN, ("R", "H"))
        else:
            who = "X" if t == "B" else "OR"
            full(c, x + 1.35, y + 1.4, "R", who, OUT, ("R", "H"))
            c.text((x + 3.3, y + 1.4), "$-\\,\\mathrm{" + who + "}$", pos="above", color=OUT, gap=4)
            m = (x + 5.0, y + 1.5)
            c.circle(m, 0.3, fill=tint(HEAVY, 0.75), color=HEAVY, width=1.0)
            atom(c, m, "C")
            c.text((m[0] + 0.33, m[1] + 0.33), "$+$")
            for q, v in (((m[0], m[1] + 1.1), "R"), ((m[0] - 0.9, m[1] - 0.6), "R"), ((m[0] + 0.9, m[1] - 0.6), "H")):
                atom(c, q, v)
                bond(c, m, q, a=0.32, b=0.24)
