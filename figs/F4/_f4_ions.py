"""Ions and molecules for F4: the Lewis structure of a record with its middle at a given place."""

from chb.figlib import molecules
from chb.figlib import elements as el
from chb.figlib.tikz import Canvas


def ion(c, name, x, y, bond=0.74, **kw):
    """The Lewis structure of structures/<name>.yaml with its middle at (x, y). Gives the drawing with its box."""
    mol = molecules.structure(f"structures/{name}.yaml")
    b = molecules.lewis(Canvas(), mol, bond=bond, **kw).box
    return molecules.lewis(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), bond=bond, **kw)


def named(c, name, x, y, low, sym, charge, words, note="", bond=0.74, **kw):
    """An ion with its formula, its name and a note in three lines under it, from the height low down."""
    d = ion(c, name, x, y, bond, **kw)
    c.label((x, low), el.formula(sym, charge) if charge else rf"\mathrm{{{sym}}}", pos="center")
    c.text((x, low - 0.48), r"\strut " + words)
    if note:
        c.text((x, low - 0.93), r"\strut " + note, color="muted")
    return d


__all__ = ["el", "ion", "named"]
