"""B2, Chapter 10, fig:rsp-haem-takes-one. The haem of cytochrome c from the coordinates of 1HRC."""

from _b2_10 import ELECTRON, IRON, OXYGEN, SULFUR, page, say
from _b2_10_space import bonds, cytochrome
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-10-haem-takes-one", size=(FULL, H), kind="molecule-3d",
        alt="A flat ring system lies seen from the side and a little from above. In its middle is iron, held by four nitrogen atoms. Above the iron "
            "stands the ring of histidine 18, 2.04 angstrom away, and below it the sulfur atom of methionine 80, 2.32 angstrom away.")
def draw(c):
    page(c, FULL, H)
    atoms, _ = cytochrome(28.0, 20.0)
    s, X, Y = 0.53, 5.0, 4.0
    put = lambda q: (X + s * q[0], Y + s * q[1])
    show = lambda k: k[0] == "HEC" or k[0] in ("HIS18", "MET80") and k[1] not in ("N", "C", "O")
    ink = {"HEC": "#B45309", "HIS18": ELECTRON, "MET80": "#A16207"}
    colour = {"N": ELECTRON, "O": OXYGEN, "S": SULFUR, "FE": IRON}
    things = []
    for a, b in bonds(atoms):
        if show(a) and show(b):
            q, w = atoms[a][1], atoms[b][1]
            things.append(((q[2] + w[2]) / 2, put(q), put(w), ink[a[0]], None))
    for k, (e, q) in atoms.items():
        if show(k) and e != "C":
            things.append((q[2] + 0.3, put(q), None, colour[e.upper()], 0.3 if e.upper() == "FE" else 0.14))
    fe = atoms["HEC", "FE"][1]
    for u, a in (("HEC", "NA"), ("HEC", "NB"), ("HEC", "NC"), ("HEC", "ND"), ("HIS18", "NE2"), ("MET80", "SD")):
        q = atoms[u, a][1]
        c.segment(put(fe), put(q), color="ink", width=1.4, dash="dashed")
    for z, q, w, col, r in sorted(things, key=lambda t: t[0]):
        if w:
            c.segment(q, w, color=col, width=2.6)
        else:
            c.circle(q, r, n=20, fill=col, color="white", width=0.6)
    say(c, 5.3, 3.68, "Fe", "right")
    say(c, 9.6, 6.6, "histidine 18", "right", ELECTRON)
    say(c, 9.6, 6.15, "N to Fe 2.04 Å", "right")
    say(c, 9.6, 1.45, "methionine 80", "right", "#A16207")
    say(c, 9.6, 1.0, "S to Fe 2.32 Å", "right")
    say(c, 9.6, 4.1, "the ring", "right", "#B45309")
    say(c, 9.6, 3.65, "four N to Fe, 1.95 to 2.04 Å", "right")
