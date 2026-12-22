"""F4, Chapter 3, fig:sal-blue-white. Photographs of copper(II) sulfate with its water and without it."""

from _f4_tags import page

from chb.figlib import WIDE, figure, photo


@figure("f4-03-blue-and-white", size=(WIDE, 1.97), aspect="auto", kind="photograph",
        alt="Two photographs. On the left, blue lumps and blue powder of copper(II) sulfate with five waters. On the "
            "right, a white powder of copper(II) sulfate without water in a closed jar.")
def blue_and_white(c):
    page(c, WIDE, 1.97)
    for x, w, name, tex in ((0.1, 5.1, "copper-sulfate-blue", r"\mathrm{CuSO_4\cdot 5\,H_2O}"),
                         (6.35, 3.56, "copper-sulfate-white", r"\mathrm{CuSO_4}")):
        picture = photo.read(f"photos/{name}")
        photo.show(c, picture, w, at=(x, 4.4), credit=False)
        c.label((x + w / 2, 4.7), tex, pos="center")
        c.text((x, 0.5), f"{picture.record['author']}, {picture.record['licence']}", pos="right", gap=0,
               color="muted")
