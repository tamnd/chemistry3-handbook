"""B2, Chapter 7, fig:cit-where-break. Where the pair goes when carbon dioxide leaves, for three ions."""

from _b2_07 import FULL, LABEL, RIGHT, SMALL, WRONG, bend, cross, figure, hook, lines, mol, page, say, thick

H = 2.75


@figure("b2-07-where-it-can-break", size=(FULL, H), kind="structure",
        alt="Three ions, each with a thick bond to its carboxylate. Acetate: the pair would stay on a bare CH3, a cross. Then an ion with a C=O two atoms away from the carboxylate: an arrow takes the pair to the next bond, and a second one takes the pair of the C=O to oxygen, a tick. Pyruvate: the C=O stands right beside the carboxylate, so a helper is needed.")
def draw(c):
    page(c, FULL, H)
    y = 4.25
    c.segment((4.05, 0.3), (4.05, 6.6), color="#D5D9DE", width=0.8)
    c.segment((9.35, 0.3), (9.35, 6.6), color="#D5D9DE", width=0.8)
    d = mol(c, "ethanoate", 2.0, y, bond=0.95)
    thick(c, d, 1, 2)
    e = mol(c, "3-oxobutanoate", 6.7, y, bond=0.95)
    thick(c, e, 4, 5)
    a, b = e.atom(4), e.atom(5)
    m = (a + b) / 2
    n = (e.atom(2) + e.atom(4)) / 2
    bend(c, (m[0] - 0.05, m[1] - 0.12), (n[0] + 0.05, n[1] - 0.12), 0.45, RIGHT, 1.5) if a[1] < b[1] else bend(c, tuple(m), tuple(n), -0.45, RIGHT, 1.5)
    o = (e.atom(2) + e.atom(3)) / 2
    bend(c, (o[0] - 0.14, o[1]), (e.atom(3)[0] - 0.26, e.atom(3)[1] + 0.05), 0.3, RIGHT, 1.5)
    g = mol(c, "pyruvate", 11.4, y, bond=0.95)
    thick(c, g, 2, 4)
    for x, t in ((2.0, "acetate"), (6.7, "C=O at the right distance"), (11.4, "pyruvate")):
        say(c, x, 6.35, t, color="mutedtext")
    cross(c, 2.0, 2.3)
    hook(c, 6.7, 2.3)
    say(c, 11.4, 2.3, "?", color=LABEL, size="large")
    lines(c, 2.0, 1.6, ["The pair would stay", "on a bare CH₃.".replace("CH₃", r"$\mathrm{CH_3}$"), "The road is closed."], size=SMALL)
    lines(c, 6.7, 1.6, ["The pair goes to the next bond,", "and the pair of the C=O goes", "up to oxygen."], size=SMALL)
    lines(c, 11.4, 1.6, ["The C=O is one atom", "too near. A helper", "must take the pair."], size=SMALL)
    assert WRONG
