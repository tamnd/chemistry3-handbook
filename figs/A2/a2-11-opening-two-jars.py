"""A2, Chapter 11, fig:noe-opening. Two jars with a label and one without, and the drawings of thymol and carvacrol."""

from _a2_11 import FULL, GREY, STRUT, figure, math, np, page, ring, tint, words

GLASS, HERB = "#64748B", "#4D7C0F"


def jar(c, x, y, w, h, label):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.25, color=GLASS, width=1.6, fill=tint(GLASS, 0.93))
    c.rounded_rect(x - w / 2 + 0.18, y + h, x + w / 2 - 0.18, y + h + 0.42, 0.08, color=GLASS, width=1.6, fill=tint(GLASS, 0.7))
    c.rounded_rect(x - w / 2 + 0.12, y + 0.12, x + w / 2 - 0.12, y + 0.62 * h, 0.15, color=None, fill=tint(HERB, 0.75))
    random = np.random.default_rng(round(10 * x))
    for u, v, t in random.uniform(size=(60, 3)):                             # crumbs
        a, b = x - w / 2 + 0.3 + u * (w - 0.6), y + 0.25 + v * (0.62 * h - 0.45)
        c.segment((a, b), (a + 0.13 * math.cos(6.3 * t), b + 0.13 * math.sin(6.3 * t)), color=HERB, width=1.3)
    c.rounded_rect(x - 0.42 * w, y + 0.24 * h, x + 0.42 * w, y + 0.24 * h + 0.75, 0.05, color=GREY, width=0.8 if label else 1.2, fill="white",
                   dash="solid" if label else "dashed")
    c.text((x, y + 0.24 * h + 0.375), STRUT + (label or "?"), size=None if label else "large")


@figure("a2-11-opening-two-jars", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Three jars with dry green crumbs. The left one has the label thyme and above it stands the drawing of thymol. The right one "
            "has the label oregano and above it stands carvacrol. The jar in the middle has an empty place with a question mark. Both "
            "drawings have a ring with CH3 on top and the propan-2-yl group at the foot. The OH group is beside the propan-2-yl group "
            "in thymol and beside CH3 in carvacrol.")
def jars(c):
    page(c, FULL, 3.0)
    for x, label in ((2.45, "thyme"), (6.73, ""), (11.0, "oregano")):
        jar(c, x, 0.1, 2.5, 2.1, label)
    ring(c, "thymol", 2.45, 5.3, 0.66, top="CH3")
    ring(c, "carvacrol", 11.0, 5.3, 0.66, top="CH3")
    words(c, 4.7, 5.35, "thymol")
    words(c, 8.65, 5.35, "carvacrol")
