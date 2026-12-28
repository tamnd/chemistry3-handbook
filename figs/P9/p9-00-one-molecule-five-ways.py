"""P9, Preface, fig:p9-five-ways. One excited molecule and its five ways out."""

from _p9_00 import (
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    SHINE,
    STAR,
    ball,
    card,
    figure,
    light,
    page,
    turn,
    wavy,
    way,
    words,
)

H = 3.1
WAYS = (("heat", HEAT, "gives its energy to the shaking of the neighbours", "2, 3, 9"), ("glow", GLOW, "gives a photon back, mostly within nanoseconds", "2, 3, 5"),
        ("afterglow", STAR, "turns a spin, waits, and gives a photon late", "4"), ("theft or jump", SHINE, "a neighbour takes the energy", "6, 7"),
        ("reaction", DONE, "a bond breaks, forms or turns, or a charge moves", "8 to 14"))


@figure("p9-00-one-molecule-five-ways", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A photon comes from the left to a molecule and lifts it. Five arrows leave the excited molecule, one for each way out. "
            + " ".join(f"{name.capitalize()}: {what}, Chapters {ch}." if "," in ch or "to" in ch else f"{name.capitalize()}: {what}, Chapter {ch}." for name, _, what, ch in WAYS))
def ways(c):
    page(c, FULL, H)
    mid = 2.54 * H / 2
    light(c, (0.15, mid), (1.65, mid), color=SHINE, width=2.6)
    words(c, 0.9, mid + 0.42, "one photon")
    ball(c, 2.25, mid, r=0.42, excited=True)
    words(c, 2.0, mid - 0.95, "one excited", color=GREY)
    words(c, 2.0, mid - 1.37, "molecule", color=GREY)
    step = 1.48
    for k, (name, ink, what, chapters) in enumerate(WAYS):
        y = mid + (2 - k) * step
        a, b = (2.85, mid + (2 - k) * 0.2), (4.75, y)
        if name == "heat":
            wavy(c, a, b, color=ink, width=1.6, turns=5)
        elif name == "afterglow":
            turn(c, a, b, color=ink, width=2.0)
        elif name == "glow":
            light(c, a, b, color=ink, width=2.2)
        else:
            way(c, a, b, color=ink, width=2.0)
        card(c, 4.95, y - 0.6, 13.3, y + 0.6, color=ink, width=1.1)
        words(c, 5.15, y + 0.25, rf"\textbf{{{name}}}", pos="right", color=ink)
        words(c, 13.1, y + 0.25, ("Chapter " if chapters == "4" else "Chapters ") + chapters, pos="left", color=GREY)
        words(c, 5.15, y - 0.25, what, pos="right")
