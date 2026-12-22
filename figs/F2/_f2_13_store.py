"""Shared by the figures of F2, Chapter 13, on the store: bottles and jars with their names, a tray, and the groups with their colours.

A thing stands with the middle of its floor at (x, y), in centimetres of its own page. The colour of a bottle is the colour of its group.
"""

from _f2_13 import ACID, GOOD, SOLID, SOLVENT, STEEL, tint, words

OXIDIZER = "#A12A5E"
# Name in lines, colour of the group, the pictograms of fire and of burns on its label (CLP Regulation, Annex VI).
TEN = [(["acetic", "acid"], ACID, ("GHS02", "GHS05")), (["acetone"], SOLVENT, ("GHS02",)), (["ammonia", "solution"], GOOD, ("GHS05",)), (["copper", "sulfate"], SOLID, ("GHS05",)),
       (["hexane"], SOLVENT, ("GHS02",)), (["hydrogen", "peroxide"], OXIDIZER, ("GHS03", "GHS05")), (["nitric", "acid"], ACID, ("GHS03", "GHS05")),
       (["phosphoric", "acid"], ACID, ("GHS05",)), (["sodium", "chloride"], SOLID, ()), (["sodium", "hydroxide"], GOOD, ("GHS05",))]
SOLIDS = ("copper", "chloride", "hydroxide")


def bottle(c, x, y, name=(), colour=SOLVENT, w=1.12, h=1.75, level=0.62, cap=STEEL, size="scriptsize"):
    """A bottle with a cap and its name on a white label."""
    s = 0.74 * h
    if level:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * s), (x - w / 2, y + level * s)], fill=tint(colour, 0.6), color=None)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + s), (x + 0.18 * w, y + 0.88 * h), (x + 0.18 * w, y + 0.93 * h), (x - 0.18 * w, y + 0.93 * h),
            (x - 0.18 * w, y + 0.88 * h), (x - w / 2, y + s)], closed=True, width=1.0)
    c.rounded_rect(x - 0.24 * w, y + 0.9 * h, x + 0.24 * w, y + 1.02 * h, 0.03, fill=cap, color=None)
    plate(c, x, y + 0.36 * h, name, colour, w, size)


def pot(c, x, y, name=(), colour=SOLID, w=1.12, h=1.45, size="scriptsize"):
    """A jar with a solid in it, a lid and its name on a white label."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.6 * h), (x - w / 2, y + 0.66 * h)], fill=tint(colour, 0.6), color=None)
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.86 * h, 0.07, width=1.0)
    c.rounded_rect(x - 0.53 * w, y + 0.86 * h, x + 0.53 * w, y + h, 0.03, fill=STEEL, color=None)
    plate(c, x, y + 0.42 * h, name, colour, w, size)


def plate(c, x, y, name, colour, w, size="scriptsize"):
    if name:
        n = len(name)
        if set(name) & {"ammonia", "hydrogen", "phosphoric", "hydroxide"}:
            size = "tiny"
        c.rounded_rect(x - w / 2 - 0.05, y - 0.17 * n - 0.03, x + w / 2 + 0.05, y + 0.17 * n + 0.03, 0.04, fill="white", color=colour, width=0.8)
        words(c, x, y + 0.165 * (n - 1), list(name), size=size, step=0.33 if size != "tiny" else 0.29)


def tray(c, x0, x1, y, up=0.35):
    c.path([(x0 - 0.05, y + up), (x0, y), (x1, y), (x1 + 0.05, y + up)], color=STEEL, width=1.8)


__all__ = ["ACID", "GOOD", "OXIDIZER", "SOLID", "SOLIDS", "SOLVENT", "STEEL", "TEN", "bottle", "plate", "pot", "tint", "tray", "words"]
