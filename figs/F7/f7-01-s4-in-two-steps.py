"""F7, Chapter 1, fig:kal-s4. Methane in a cube at the start, after a quarter turn, and after the mirror across the axis."""

from _f7 import IMPROPER, MIRROR, TURN, _spot, axis, page, plane
from _f7_01 import MARKED, box, cross, hook, methane

from chb.figlib import FULL, figure


@figure("f7-01-s4-in-two-steps", size=(FULL, 2.5), kind="molecule-3d",
        alt="A cube three times, with a carbon atom in the middle and hydrogen atoms at four of its eight corners. After a turn by 90 degrees about the upright axis the atoms sit at the other four corners, with a red cross. After the flat mirror through the middle they sit at the first four corners again, with a green hook.")
def steps(c):
    page(c, FULL, 2.5)
    turned = [(z, y, -x) for x, y, z in MARKED]
    done = [(x, -y, z) for x, y, z in turned]
    assert not set(turned) & set(MARKED) and set(done) == set(MARKED)
    for k, places in enumerate((MARKED, turned, done)):
        v = (24, 20, 0.95, (2.2 + 4.52 * k, 3.35))
        more = methane(c, v, places, ghosts=[p for p in MARKED if p not in places])
        rod = [(z, d) for z, d in axis(c, (0, 1, 0), 4, *v, half=1.75, improper=True, clear=0.3)]
        if k == 2:
            more += plane(c, (0, 1, 0), *v, half=1.35, up=(0, 0, 1))
        box(c, (1, 1, 1), v, faces=False, more=[*more, *rod])
        c.text((v[3][0] - 0.2, 0.45), ("start", "turn by 90°", "then the mirror")[k].replace("°", r"$^\circ$"), color=("ink", TURN, MIRROR)[k])
        if k:
            (cross if k == 1 else hook)(c, (v[3][0] + (1.3 if k == 1 else 1.55), 0.45))
            c.arrow((v[3][0] - 2.6, 3.35), (v[3][0] - 1.95, 3.35), color=IMPROPER, width=1.5)
    assert _spot((0, 1, 0), 24, 20, 1, (0, 0))[0][1] > 0
