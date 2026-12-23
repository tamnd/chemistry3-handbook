"""S15, Chapter 3, fig:tbl-copper-sulfate. Photographs of copper sulfate with its water and without it."""

from _s15 import page

from chb.figlib import FULL, figure, photo


@figure("s15-03-copper-sulfate", size=(FULL, 2.3), kind="photograph", aspect="auto",
        alt="Two photographs. On the left blue lumps and blue powder of copper sulfate with five waters, 249.7 g/mol. On the right a white powder of copper sulfate without water in a closed jar, 159.6 g/mol.")
def f(c):
    page(c, FULL, 2.3)
    for x, w, name, tex, mass in ((0.2, 6.3, "copper-sulfate-blue", r"\mathrm{CuSO_4\cdot 5\,H_2O}", "249.7"),
                                  (8.0, 4.4, "copper-sulfate-white", r"\mathrm{CuSO_4}", "159.6")):
        picture = photo.read(f"photos/{name}")
        photo.show(c, picture, w, at=(x, 5.05), credit=False)
        c.label((x + w / 2, 5.45), tex + rf",\ {mass}\ \mathrm{{g/mol}}", pos="center")
        c.text((x, 0.35), f"{picture.record['author']}, {picture.record['licence']}", pos="right", gap=0, color="muted")
