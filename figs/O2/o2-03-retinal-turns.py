"""O2, Chapter 3, fig:imi-retinal-turns. The dye before and after the turn at the bond 11-12. The still twin of interactive/retinal-turns."""
# above: the places of the crystal 1U19. Below: the same places after a turn about the bond 11-12 only, to 180 degrees

from _o2_03 import FILL, FULL, IN, OUT, POCKET, TIES, figure, lines, models, np, page, solid, tint, turn_bond, words

COLOURS = "real"
H = 2.95
SCALE = 0.56


@figure("o2-03-retinal-turns", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two models of the chain of retinal, one above the other, with the ring at the same place on the left. Above: the bent form of the crystal, "
            "with an angle of 41 degrees at the bond 11-12, and 10.0 angstroms from the ring to the end of the chain. Below: the stretched form, "
            "with 180 degrees and 11.1 angstroms. The bond 11-12 has a coloured band behind it, and the end of the chain is at another place.")
def turns(c):
    page(c, FULL, H)
    ties = [t for t in TIES if max(t[:2]) <= 20]
    for y, angle, rows in ((5.35, 41, ("before the light", "angle at 11-12: 41°")), (1.95, 180, ("after the light", "angle at 11-12: 180°"))):
        q = turn_bond(angle)
        atoms = [(POCKET[i][0], *map(float, q[i])) for i in range(20)]
        p = [models._place(v, 0, 0, (3.45, y), SCALE)[0] for v in q]
        c.segment(tuple(p[13]), tuple(p[14]), color=tint(OUT, 0.6), width=17, layer=FILL)
        c.segment(tuple(p[2]), tuple(p[17]), color=IN, width=1.0, dash="dashed", layer=FILL)
        models.molecule(c, solid(atoms, ties), 0, 0, SCALE, at=(3.45, y))
        lines(c, 8.7, y + 0.5, rows, "ink", "right")
        words(c, 8.7, y - 0.35, f"ring to end: {np.linalg.norm(q[2] - q[17]):.1f} Å", IN, "right")
