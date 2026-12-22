"""F4, Chapter 5, fig:ske-oh-or-ho. The line meets the letter of the atom that it is bonded to: OH on the right, HO on the left."""

from _f4_skel import MARK, MINUS, cross, hook, page, zigzag

from chb.figlib import WIDE, figure, molecules

B = 0.95
AWAY = {"O": 0.29, "N": 0.41}                      # how far the atom stands behind its hydrogens in the wrong drawing, in cm


def group(c, p, atom, h, left):
    """The letters of an atom with h hydrogens. The atom stands with its middle at p, and the hydrogens on one side."""
    molecules._letters(c, p, atom, h, "left" if left else "right", None)


def chain(c, x, y, atom, h, side, right):
    """A chain of two lines with a group at its end. side is the end of the chain, right says if the line meets the atom."""
    pts = zigzag((x - (0.55 if side == "right" else 0.95), y), 3, bond=B)
    end, near = (pts[2], pts[1]) if side == "right" else (pts[0], pts[1])
    s = 1 if side == "right" else -1
    stop = (near[0] + 0.72 * (end[0] - near[0]), near[1] + 0.72 * (end[1] - near[1]))
    c.path([pts[0], pts[1], stop] if side == "right" else [stop, pts[1], pts[2]], width=1.0)
    if right:
        group(c, end, atom, h, left=side == "left")
    else:                                            # the atom stands behind its hydrogen, so that the line meets H
        group(c, (end[0] + s * AWAY[atom], end[1]), atom, h, left=side == "right")


@figure("f4-05-oh-or-ho", size=(WIDE, 2.0), aspect="auto", kind="drawing",
        alt="Four pairs of drawings. Right: a chain that ends in OH on its right side, and one that begins with HO on its left side; the "
            "line meets the letter O. The same with NH2 and H2N. Wrong: the line meets the letter H of HO or of H2N, as if the chain were "
            "bonded to the hydrogen.")
def oh_or_ho(c):
    page(c, WIDE, 2.0)
    for y, atom, h in ((3.55, "O", 1), (1.55, "N", 2)):
        for x, side, ok in ((1.7, "right", True), (5.3, "left", True), (9.0, "right", False)):
            chain(c, x, y, atom, h, side, ok)
        c.path([(7.1, y - 0.5), (7.1, y + 0.9)], color="light", width=0.8)
    for x in (1.7, 5.3):
        hook(c, x - 0.1, 4.7, r=0.16)
    cross(c, 8.9, 4.7, r=0.13)
    c.text((3.5, 0.45), r"\strut the line meets O or N", color=MARK)
    c.text((9.1, 0.45), r"\strut the line meets H", color=MINUS)
