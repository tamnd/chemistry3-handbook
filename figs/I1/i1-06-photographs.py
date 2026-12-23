"""I1, Chapter 6: the photographs, and the lines of four atoms in their true colours. The records of the photographs are in photos/."""

from _i1_06 import FULL, STRUT, np, page

from chb.figlib import figure, photo

COLOURS = "real"   # dark mode of the site keeps them


def show(c, name, x, top, width, words=""):
    p = photo.read(f"photos/{name}")
    photo.show(c, p, width, at=(x, top), bar=False, credit=False)
    low = top - width * p.height / p.width
    if words:
        c.text((x + width / 2, low - 0.3), STRUT + words, size="footnotesize")
    return low


@figure("i1-06-opening-six-white-things", size=(FULL, 3.05), kind="photograph",
        alt="Six photographs in two rows: the white crust in a blue kettle, lumps of white chalk, a wall with white plaster, a broken white eggshell, two white "
            "bones on small stones, and white cliffs at the sea.")
def opening(c):
    page(c, FULL, 3.05)
    names = (("kettle-crust", "crust in a kettle"), ("chalk-lumps", "chalk"), ("wall-plaster", "plaster"),
             ("eggshell-pieces", "eggshell"), ("bleached-bones", "bone"), ("chalk-cliff", "a cliff"))
    for i, (name, w) in enumerate(names):
        show(c, name, 0.1 + 4.55 * (i % 3), 7.65 - 3.85 * (i // 3), 4.3, w)


@figure("i1-06-five-earth-metals", size=(FULL, 3.2), kind="photograph",
        alt="Five photographs of metals. A grey broken lump of beryllium, a silver block of magnesium with long crystals, and pieces of calcium, strontium and barium "
            "in glass tubes. All five shine like metals.")
def metals(c):
    page(c, FULL, 3.2)
    x = 0.12
    for name, w, wide in (("beryllium-lump", "beryllium", 2.88), ("magnesium-crystals", "magnesium", 4.60), ("calcium-in-argon", "calcium", 5.16)):
        show(c, name, x, 8.05, wide, w)
        x += wide + 0.3
    x = 0.66
    for name, w, wide in (("strontium-in-argon", "strontium", 6.35), ("barium-in-argon", "barium", 5.9)):
        show(c, name, x, 3.93, wide, w)
        x += wide + 0.3


@figure("i1-06-barium-meal", size=(0.62 * FULL, 3.55), kind="photograph",
        alt="An X-ray picture of a belly in grey. A bright white stomach at the upper right, and under it many white loops of the small bowel. The bones of the back and "
            "of the hip are pale.")
def meal(c):
    page(c, 0.62 * FULL, 3.55)
    show(c, "bowel-with-barium", 1.16, 8.98, 6.1)


@figure("i1-06-stone-burner-of-old", size=(0.62 * FULL, 3.35), kind="photograph",
        alt="A round tower of rough brown and grey stones under a blue sky. Pieces of dark wood lie between the rows of stones.")
def kiln(c):
    page(c, 0.62 * FULL, 3.35)
    show(c, "old-lime-kiln", 0.95, 8.45, 6.5)


@figure("i1-06-egg-shell-close", size=(0.7 * FULL, 2.85), kind="photograph",
        alt="A white eggshell in pieces on a white table. The largest piece stands like a cup with a broken rim, and small pieces lie around it.")
def egg(c):
    page(c, 0.7 * FULL, 2.85)
    show(c, "eggshell-pieces", 0.1, 7.16, 9.3)


@figure("i1-06-beryllium-mirror", size=(0.62 * FULL, 2.55), kind="photograph",
        alt="A mirror with six sides, coated with gold, stands on a frame and is larger than a chair. A person in a clean white suit with a mask looks at it.")
def mirror(c):
    page(c, 0.62 * FULL, 2.55)
    show(c, "webb-test-segment", 0.1, 6.35, 8.2)


# The colour of light on a screen for a wavelength in nm: red, green and blue as three soft hills, a common sketch and no measurement.
def light(nm):
    pts = [(380, (0.35, 0.0, 0.45)), (420, (0.38, 0.0, 0.85)), (440, (0.15, 0.1, 1.0)), (470, (0.0, 0.45, 1.0)), (490, (0.0, 0.85, 0.95)), (510, (0.0, 0.9, 0.35)),
           (550, (0.55, 0.95, 0.0)), (580, (1.0, 0.92, 0.0)), (610, (1.0, 0.5, 0.0)), (645, (0.95, 0.05, 0.0)), (700, (0.6, 0.0, 0.0))]
    x = [p[0] for p in pts]
    rgb = [np.interp(nm, x, [p[1][i] for p in pts]) for i in range(3)]
    return "#" + "".join(f"{round(255 * v):02X}" for v in rgb)


@figure("i1-06-fireworks-colours", size=(FULL, 2.0), kind="spectrum",
        alt="A ruler of wavelengths from 270 to 700 nm. The part under 380 nm is grey and has the word ultraviolet, the rest runs from violet over green to red. Four lines "
            "stand on it: magnesium at 285.2, calcium at 422.7, strontium at 460.7 and barium at 553.5 nm.")
def colours(c):
    page(c, FULL, 2.0)
    x0, x1 = 0.4, 13.1
    X = lambda v: x0 + (x1 - x0) * (v - 270) / 430      # noqa: E731
    c.polygon([(x0, 1.3), (X(380), 1.3), (X(380), 2.1), (x0, 2.1)], fill="#6B7078", color=None)
    c.text((X(334), 1.7), STRUT + "ultraviolet", size="footnotesize", color="white")
    n = 160
    for i in range(n):
        a, b = 380 + 320 * i / n, 380 + 320 * (i + 1) / n
        c.polygon([(X(a), 1.3), (X(b) + 0.02, 1.3), (X(b) + 0.02, 2.1), (X(a), 2.1)], fill=light(a), color=None)
    c.polygon([(x0, 1.3), (x1, 1.3), (x1, 2.1), (x0, 2.1)], width=0.9)
    for v in range(300, 701, 50):
        c.segment((X(v), 1.3), (X(v), 1.18), width=0.9)
        c.label((X(v), 1.16), str(v), pos="below", gap=1.5, size="footnotesize", tick=True)
    c.text((x1, 0.4), STRUT + "wavelength in nm", pos="left", gap=0, size="footnotesize")
    for s, name, v in (("Mg", "magnesium", 285.2), ("Ca", "calcium", 422.7), ("Sr", "strontium", 460.7), ("Ba", "barium", 553.5)):
        c.segment((X(v), 2.1), (X(v), 3.4), width=4.5, color="#6B7078" if v < 380 else light(v))
        c.segment((X(v), 1.3), (X(v), 2.1), width=1.6, color="white")
        side = "right" if s != "Ca" else "left"
        d = 0.15 if s != "Ca" else -0.15
        if s == "Mg":
            d = 0.15
        c.text((X(v) + d, 3.2), STRUT + name, pos=side, gap=0, size="footnotesize")
        c.text((X(v) + d, 2.75), STRUT + f"{v} nm", pos=side, gap=0, size="footnotesize")
    c.text((x0, 4.4), STRUT + "the strongest line of each atom", pos="right", gap=0, size="footnotesize", color="muted")
