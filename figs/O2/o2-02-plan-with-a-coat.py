"""O2, Chapter 2, fig:add-plan. Two plans on paper for a ring with a ketone and an ester. The moving figure is interactive/coat-or-no-coat."""

from _o2_02 import CENTRE, FULL, RIGHT, WRONG, both, card, cross, figure, hook, page, ring, say, sign, sk

H = 3.6


@figure("o2-02-plan-with-a-coat", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, with a cross: the ring with a ketone and an ester meets a strong hydride, and both groups change, so that the product has two OH groups. Below, with a hook: the ketone "
            "gets a ring as a coat, the strong hydride changes only the ester into a CH2OH group, and acid with water takes the coat off. The product has the ketone and the CH2OH group.")
def plan(c):
    page(c, FULL, H)
    card(c, 0.05, 6.35, 13.4, 9.05, WRONG, width=1.0)
    card(c, 0.05, 0.05, 13.4, 6.2, RIGHT, width=1.0)
    b = 0.62
    y = 7.7
    sk(c, "methyl-4-oxocyclohexane-1-carboxylate", 2.8, y, bond=b)
    sign(c, 6.6, y, "->", 1.9, "strong hydride")
    sk(c, "4-hydroxymethyl-cyclohexan-1-ol", 9.9, y, bond=b)
    cross(c, 0.45, 8.65, 0.18)
    say(c, 9.9, 6.65, "both groups changed", colour=WRONG)
    y = 4.65
    hook(c, 0.5, 5.8, 0.22)
    sk(c, "methyl-4-oxocyclohexane-1-carboxylate", 2.8, y, bond=b)
    sign(c, 6.6, y, "->", 1.9, "coat on")
    d = sk(c, "keto-ester-with-a-coat", 10.6, y, bond=b)
    ring(c, d.atom(5), CENTRE, 0.17)
    c.path([(12.95, 3.75), (12.95, 1.5), (12.6, 1.5)], color="ink", width=0.9, arrow="->")
    say(c, 12.75, 2.75, "strong hydride", pos="left")
    y = 1.5
    d = sk(c, "keto-alcohol-with-a-coat", 10.6, y - 0.05, bond=b)
    ring(c, d.atom(5), CENTRE, 0.17)
    c.arrow((7.9, y), (5.7, y), width=0.9)
    say(c, 6.8, y + 0.7, "coat off:", "acid, water")
    sk(c, "4-hydroxymethyl-cyclohexan-1-one", 3.2, y, bond=b)
    say(c, 3.2, 0.4, "only the ester changed", colour=RIGHT)
