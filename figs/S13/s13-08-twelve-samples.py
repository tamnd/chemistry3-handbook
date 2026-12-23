"""S13, Chapter 8, fig:men-twelve-samples. Twelve elements with numbers and without names."""

from chb.figlib import figure, photo


@figure("s13-08-twelve-samples", size=(4.7, 3.55), kind="photograph",
        alt="Twelve photographs in three lines, numbered 1 to 12: yellow crystals, a reddish metal, dark shining flakes, a silvery piece "
            "with crystals, a blue grey shining lump, a silvery crystal lump, a round black button, a dull grey metal, a black shining "
            "lump, a crumpled silvery foil, a silvery lump with flat faces, and grey pieces of a meteorite.")
def samples(c):
    p = photo.show(c, photo.read("photos/twelve-elements"), width=11.8, bar=False, credit=False)
    w, h = p.photo.width / 4, p.photo.height / 3
    for k in range(12):
        p.label((w * (k % 4) + 42, h * (k // 4) + 42), rf"\textbf{{{k + 1}}}")
