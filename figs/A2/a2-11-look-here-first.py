"""A2, Chapter 11, fig:noe-look-here. The OH group in colour and the two places beside it."""

from _a2_11 import FULL, PROTON, figure, math, page, plain, words

TURN = 120


@figure("a2-11-look-here-first", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="A ring of benzene with an OH group in colour. The two places beside it have dashed circles with a question mark. The words "
            "beside the drawing: this place, and this place. The other three places are empty.")
def look(c):
    page(c, FULL, 1.75)
    x, y = 6.73, 1.65
    d = plain(c, "phenol", x, y + 0.42, 0.9, turn=TURN)
    mol = d.mol
    o = next(i for i, a in enumerate(mol.atoms) if a.symbol == "O")
    first = mol._near(o)[0]
    circle = [i for i in range(len(mol.atoms)) if i != o]
    mx, my = (sum(d.at[i][k] for i in circle) / 6 for k in (0, 1))
    head = math.atan2(d.at[o][1] - my, d.at[o][0] - mx)
    c.circle(d.at[o], 0.42, n=40, color=PROTON, width=2.0)
    for i in mol._near(first):
        if i == o:
            continue
        k = math.atan2(d.at[i][1] - my, d.at[i][0] - mx)
        q = (mx + 1.95 * math.cos(k), my + 1.95 * math.sin(k))
        c.segment((mx + 0.95 * math.cos(k), my + 0.95 * math.sin(k)), (mx + 1.52 * math.cos(k), my + 1.52 * math.sin(k)), color=PROTON, width=1.4)
        c.circle(q, 0.4, n=40, color=PROTON, fill="white", width=1.6, dash="dashed")
        words(c, *q, "?", colour=PROTON, size="large")
        words(c, q[0] + (1.65 if q[0] > mx else -1.65), q[1], "who sits here?")
    assert abs(math.degrees(head) - 90) < 2
