"""B2, Chapter 4, fig:nad-pocket. NADH in human lactate dehydrogenase, from the coordinates of 1I10."""

from _b2_04 import ELECTRON, GREY, LABEL, OXYGEN, PHOSPHATE, np, page, say, tint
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
    s = 0.46
    X, Y = 5.2, 4.2
    put = lambda p: (X + s * p[0], Y + s * p[1])
    inside = lambda p: 0.1 < p[0] < 13.35 and 0.1 < p[1] < 8.5
    for a, b in zip(chain, chain[1:], strict=False):
        parts = [put(a + t * (b - a)) for t in np.linspace(0, 1, 13)]            # a piece that leaves the picture ends at its edge
        parts = [p for p in parts if inside(p)]
        if len(parts) > 1:
            c.segment(parts[0], parts[-1], color=tint(GREY, min(0.92, max(0.6, 0.78 - (a[2] + b[2]) / 120))), width=1.5, layer=BACK)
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
    for tx, ty, words, ink_ in ((1.3, 5.2, "adenine", ELECTRON), (5.6, 2.2, "two phosphates", ELECTRON), (8.9, 3.1, "working ring", ELECTRON),
                                (11.3, 5.8, "guest", LABEL), (11.7, 7.6, "histidine 192", "#0F6868"), (6.8, 7.7, "arginine 105", "#0F6868"),
                                (11.9, 3.4, "arginine 168", "#0F6868"), (3.4, 1.0, "aspartate 51", "#0F6868")):
        say(c, tx, ty, words, color=ink_)
    say(c, (p[0] + q[0]) / 2 - 0.15, (p[1] + q[1]) / 2 + 0.1, "3.3 Å", "left")
