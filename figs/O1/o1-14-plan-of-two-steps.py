"""O1, Chapter 14, fig:map-two-plans. One ether and two cuts, and what each plan gives in the flask."""

from _o1_14 import RIGHT, WRONG, backward, cross, hook, mol, page, plus, way, words

from chb.figlib import FULL, figure

H = 3.3
ROWS = [("methoxide", "2-bromo-2-methylpropane", "2-methylpropene", "an alkene: gate 4 is shut", False),
        ("tert-butoxide", "bromomethane", "2-methoxy-2-methylpropane", "the ether: gate 4 is open", True)]


@figure("o1-14-plan-of-two-steps", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The target 2-methoxy-2-methylpropane, twice, with an open arrow to a plan. Plan 1: methoxide and "
            "2-bromo-2-methylpropane; forwards they give 2-methylpropene, an alkene, and the plan has a cross. Plan 2: the "
            "tert-butoxide ion and bromomethane; forwards they give the ether, and the plan has a hook.")
def two_plans(c):
    page(c, FULL, H)
    for k, (rich, poor, gives, say, good) in enumerate(ROWS):
        y = 6.9 - 4.25 * k
        d = mol(c, "2-methoxy-2-methylpropane", 0.4, y, 0.75)
        x = d.box[2] + 0.35
        backward(c, (x, y), 1.1)
        a = mol(c, rich, x + 1.5, y, 0.75)
        plus(c, a.box[2] + 0.4, y)
        mol(c, poor, a.box[2] + 0.75, y, 0.75)
        ink = RIGHT if good else WRONG
        words(c, 0.5, y - 1.85, "forwards", "mutedtext", "right")
        x = way(c, 2.4, y - 1.85, 1.1, ink)
        e = mol(c, gives, x + 0.4, y - 1.85, 0.6)
        words(c, e.box[2] + 0.5, y - 1.85, say, ink, "right")
        (hook if good else cross)(c, 12.6, y - 1.85)
    c.segment((0.3, 4.0), (13.1, 4.0), color="light", width=0.8)
