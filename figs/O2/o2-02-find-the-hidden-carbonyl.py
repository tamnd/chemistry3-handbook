"""O2, Chapter 2, fig:add-hidden. Three sugars in their rings and their open forms."""

from _o2_02 import CENTRE, FULL, both, figure, page, ring, say, sk, tint

H = 3.6
ROWS = (("glucose", "beta-d-glucose", -90, 6, "glucose-open", 2, "an aldehyde"), ("ribose", "beta-d-ribofuranose", 0, 5, "ribose-open", 5, "an aldehyde"),
        ("fructose", "beta-d-fructopyranose", 0, 5, "fructose-open", 3, "a ketone"))


@figure("o2-02-find-the-hidden-carbonyl", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows. Glucose: a ring of six and its open chain with C=O at the end, an aldehyde. Ribose: a ring of five and its open chain, an aldehyde. Fructose: a ring "
            "of six and its open chain with C=O at the second carbon atom, a ketone. A teal ring marks the carbon atom with two oxygen atoms in the closed form and the "
            "carbon atom of C=O in the open form.")
def hidden(c):
    page(c, FULL, H)
    c.rounded_rect(7.0, 0.05, 13.4, 9.05, 0.12, color=None, fill=tint(CENTRE, 0.95))
    for k, (name, closed, turn, a, open_, b, kind) in enumerate(ROWS):
        y = (7.7, 4.45, 1.55)[k]
        d = sk(c, closed, 4.0, y, bond=0.62, turn=turn)
        ring(c, d.atom(a), CENTRE, 0.18, 1.6)
        both(c, (6.35, y), 1.0)
        e = sk(c, open_, 10.4, y - 0.05, bond=0.62)
        ring(c, e.atom(b), CENTRE, 0.18, 1.6)
        say(c, 0.2, y + 0.2, name, pos="right")
        say(c, 0.2, y - 0.25, "ring of six" if k != 1 else "ring of five", pos="right", colour="mutedtext")
        say(c, 13.25, y - 1.25, kind, pos="left", colour=CENTRE)
        if k:
            c.segment((0.1, y + 1.45), (13.35, y + 1.45), color="light", width=0.8)
