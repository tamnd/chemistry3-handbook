"""B2, Chapter 4, fig:nad-pocket. NADH in human lactate dehydrogenase, from the coordinates of 1I10."""

from _b2_04 import ELECTRON, GREY, LABEL, OXYGEN, PHOSPHATE, page, tint
from _b2_04_space import bonds, scene
from chb.figlib import BACK, FULL, figure

H = 3.4


@figure("b2-04-pocket", size=(FULL, H), kind="molecule-3d",
        alt="A long molecule lies from left to right in a tangle of grey line. Its left end is adenine, held at two OH of a sugar by aspartate 51. "
            "In the middle are two phosphates. Its right end is the working ring. Beside this ring lies the small guest, and a dotted line of 3.3 "
            "angstrom joins them. Histidine 192 and the arginines 105 and 168 stand around the guest.")
def draw(c):
    page(c, FULL, H)
    atoms, chain = scene()
    s = 0.52
    X, Y = 6.1, 4.55
    put = lambda p: (X + s * p[0], Y + s * p[1])
    inside = lambda p: 0.1 < p[0] < 13.35 and 0.1 < p[1] < 8.5
    for a, b in zip(chain, chain[1:], strict=False):
        p, q = put(a), put(b)
        if inside(p) and inside(q) and (a[2] + b[2]) / 2 < 9:
            z = (a[2] + b[2]) / 2
            c.segment(p, q, color=tint(GREY, min(0.88, max(0.55, 0.7 - z / 60))), width=1.5, layer=BACK)
    ink = {"NADH": ELECTRON, "guest": LABEL}
    show = {"NADH", "guest", "Asp 51", "His 192", "Arg 105", "Arg 168"}
    atom = {"O": OXYGEN, "N": "#1D4ED8", "P": PHOSPHATE}
    things = []
    for a, b in bonds(atoms):
        if a[0] in show and not (a[0] not in ink and {a[1], b[1]} & {"N", "O"}):
            p, q = atoms[a][1], atoms[b][1]
            things.append(((p[2] + q[2]) / 2, "bond", put(p), put(q), ink.get(a[0], "#0F6868"), 3.0 if a[0] in ink else 2.0))
    for (u, name), (e, p) in atoms.items():
        if u in show and e != "C" and not (u not in ink and name in ("N", "O")):
            things.append((p[2] + 0.3, "ball", put(p), atom[e]))
    for t in sorted(things, key=lambda t: t[0]):
        if t[1] == "bond":
            c.segment(t[2], t[3], color=t[4], width=t[5])
        else:
            c.circle(t[2], 0.12, n=20, fill=t[3], color="white", width=0.5)
    p, q = put(atoms["NADH", "C4N"][1]), put(atoms["guest", "C1"][1])
    c.segment(p, q, color="ink", width=1.8, dash="dotted")
