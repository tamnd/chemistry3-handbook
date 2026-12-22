"""F4, Chapter 13, fig:wor-look-alike. Two names of medicines that differ in two letters, and the same with capitals."""

from _f4_world import MARK, STRUT, page

from chb.figlib import WIDE, figure

ONE, TWO = "prednisolone", "prednisone"
assert ONE.replace("ol", "", 1) == TWO


@figure("f4-13-look-alike", size=(WIDE, 1.3), aspect="auto", kind="drawing",
        alt="Two rows. First prednisolone and prednisone in small letters. Then predniSOLONE and predniSONE, with capitals in the part "
            "that differs.")
def look_alike(c):
    page(c, WIDE, 1.3)
    for k, (words, colour) in enumerate((((ONE, TWO), "ink"), (("predniSOLONE", "predniSONE"), MARK))):
        for x, w in zip((2.9, 7.9), words, strict=True):
            c.label((x, 2.45 - 1.5 * k), rf"\mathrm{{{w}}}", pos="center", size="Large", color=colour)
    c.text((5.4, 1.7), STRUT + "with capitals in the part that differs:", color="mutedtext")
