"""P2, Chapter 2, fig:sol-exr-five-bottles. For a problem: five clear liquids, each mixed with each on a dark plate."""

from chb.figlib import FULL, figure

# what is in the bottles, and the pairs that give a solid by the solubility map
BOTTLE = {"A": ("Na+", "CO3"), "B": ("Na+", "Cl"), "C": ("Mg", "SO4"), "D": ("Na+", "OH"), "E": ("Ba", "Cl")}
SOLID = {("Mg", "CO3"), ("Ba", "CO3"), ("Ba", "SO4"), ("Mg", "OH")}
PLATE, DROP = "#33506B", "#5F8FB5"


def cloudy(a, b):
    (p, q), (r, s) = BOTTLE[a], BOTTLE[b]
    return (p, s) in SOLID or (r, q) in SOLID


COUNT = {a: sum(cloudy(a, b) for b in BOTTLE if b != a) for a in BOTTLE}
assert COUNT == {"A": 2, "B": 0, "C": 3, "D": 1, "E": 2}


@figure("p2-02-problem-five-bottles", size=(FULL, 2.45), kind="drawing",
        alt="A dark plate with five rows and five columns of drops, A to E. White drops: A with C, A with E, C with D and "
            "C with E. All drops of B are clear.")
def five_bottles(c):
    w, h, names = 2.3, 1.45, list(BOTTLE)
    c.rounded_rect(0, 0, 5 * w, 5 * h, 0.25, color=None, fill=PLATE)
    for i, a in enumerate(names):
        c.text(((i + 0.5) * w, 5 * h + 0.5), a)
        c.text((-0.5, (4.5 - i) * h), a)
        for j, b in enumerate(names):
            p = ((j + 0.5) * w, (4.5 - i) * h)
            c.circle(p, 0.52, color="white", width=0.5, fill="#F4F6F8" if cloudy(a, b) else DROP)
            if not cloudy(a, b):
                c.arc(p, 0.34, 110, 165, color="white", width=0.8)
    for y, white, words in ((5.0, False, "stays clear"), (2.4, True, "turns white")):
        c.rounded_rect(13.4, y - 0.75, 14.9, y + 0.75, 0.2, color=None, fill=PLATE)
        c.circle((14.15, y), 0.52, color="white", width=0.5, fill="#F4F6F8" if white else DROP)
        if not white:
            c.arc((14.15, y), 0.34, 110, 165, color="white", width=0.8)
        c.text((15.3, y), words, pos="right", gap=0)
    c.view(-1.0, 22.0, -0.1, 8.2)
