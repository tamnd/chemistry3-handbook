"""F7, Chapter 1, fig:kal-s6. Ethane from the side with its S6 axis, and the two steps seen along the bond."""

from _f7 import IMPROPER, MIRROR, TURN, axis, page, plane
from _f7_01 import DARK, SHADE, cross, hook, polar

from chb.figlib import FULL, figure, models, molecules


def along(c, at, front, back, dot, r=0.42, long=1.02):
    """Ethane along the bond. front and back are the angles of the three hydrogen atoms, dot = (angle, is it in front) has a small mark."""
    for a in back:
        c.segment(polar(r, a, at), polar(long, a, at), width=1.4, color="muted")
    c.circle(at, r, color=DARK, fill=SHADE, width=1.0)
    for a in front:
        c.segment(at, polar(long, a, at), width=2.0)
    for a in back:
        c.circle(polar(long, a, at), 0.2, color=DARK, fill=SHADE, width=0.9)
    for a in front:
        c.circle(polar(long, a, at), 0.2, color=DARK, fill="white", width=1.3)
    c.circle(polar(long, dot, at), 0.08, color=None, fill=IMPROPER)


@figure("f7-01-s6-of-ethane", size=(FULL, 2.2), kind="molecule-3d",
        alt="Left, ethane from the side with a green axis along the bond and an orange plane across its middle. Right, three views along the bond. White balls are in front, blue ones at the back. After a turn by 60 degrees the white balls sit where blue ones were, with a red cross. After the mirror the white and the blue have changed places and the picture is the first one again, with a green hook.")
def ethane(c):
    page(c, FULL, 2.2)
    v = (24, 12, 0.95, (2.5, 3.0))
    mol = molecules.structure("structures/ethane.yaml")
    models.molecule(c, mol, *v[:2], scale=v[2], at=v[3], more=[*axis(c, (1, 0, 0), 6, *v, half=1.95, improper=True, clear=0), *plane(c, (1, 0, 0), *v, half=1.35, up=(0, 1, 0))])
    c.label((4.55, 4.35), "S_6", pos="center", color=IMPROPER)
    c.text((2.5, 0.4), "from the side")
    c.segment((4.95, 0.3), (4.95, 5.2), color="light", width=0.8)
    front, back = {90, 210, 330}, {30, 150, 270}
    turned = {(a + 60) % 360 for a in front}, {(a + 60) % 360 for a in back}
    assert turned == (back, front)
    for k, (f, b, dot) in enumerate(((front, back, 90), (*turned, 150), (turned[1], turned[0], 150))):
        at = (6.4 + 2.8 * k, 3.1)
        along(c, at, sorted(f), sorted(b), dot)
        c.text((at[0], 1.15), ("start", "turn by 60$^\\circ$", "then the mirror")[k], color=("ink", TURN, MIRROR)[k])
        if k:
            (cross if k == 1 else hook)(c, (at[0], 0.45))
            c.arrow((at[0] - 1.62, 3.1), (at[0] - 1.18, 3.1), color=IMPROPER, width=1.4)
