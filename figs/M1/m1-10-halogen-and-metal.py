"""M1, Chapter 10: halogen and metal."""

from _m1_10 import arrow, bow, end_of_chain, lines, page, scheme, words

from chb.figlib import FULL, figure


H = 1.9


@figure("m1-10-halogen-and-metal", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: the last unit of polystyrene with a bromine atom, and a copper ion with the oxidation number +1. Three half arrows. Right: the chain with one electron at its last carbon atom, and "
            "the copper ion with the bromine atom, oxidation number +2.")
def halogen(c):
    page(c, FULL, H)
    b = 0.8
    d, at = scheme(c, end_of_chain("[Br:60]", {60: (3.15, 0.36)}), 1, 0.4, 2.65, bond=b, rest=(1,))
    p, q = at(3), at(60)
    y = q[1]
    cu = (q[0] + 2.0, y)
    words(c, *cu, r"$\mathrm{Cu}^{+}$")
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    bow(c, (m[0] - 0.06, m[1] + 0.1), (p[0] + 0.02, p[1] + 0.22), 0.42)
    new = (q[0] + cu[0]) / 2 - 0.02
    bow(c, (m[0] + 0.1, m[1] + 0.12), (new - 0.06, y + 0.16), 0.75)
    bow(c, (cu[0] - 0.05, y + 0.24), (new + 0.08, y + 0.16), 0.38)
    x = cu[0] + 0.85
    for s in (0.09, -0.09):
        arrow(c, (x if s > 0 else x + 0.9, 2.9 + s), (x + 0.9 if s > 0 else x, 2.9 + s), width=0.9)
    e, to = scheme(c, end_of_chain(electron=True), 1, x + 1.4, 2.65, bond=b, rest=(1,), glow=(3,))
    z = e.box[2] + 0.7
    y = to(3)[1] + 0.2
    words(c, z, y, "Br")
    c.segment((z + 0.24, y), (z + 0.66, y), color="ink", width=0.9)
    words(c, z + 1.06, y, r"$\mathrm{Cu}^{+}$")
    lines(c, cu[0] - 0.1, y - 1.25, ("oxidation", "number +1"), "mutedtext")
    lines(c, z + 0.6, y - 1.25, ("oxidation", "number +2"), "mutedtext")
    words(c, (d.box[0] + p[0]) / 2 + 0.3, 0.4, "asleep")
    words(c, (e.box[0] + to(3)[0]) / 2 + 0.3, 0.4, "awake")
