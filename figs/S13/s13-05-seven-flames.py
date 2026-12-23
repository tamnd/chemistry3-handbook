"""S13, Chapter 5, fig:fla-seven-flames. Seven photographs of one burner, each with a little of another salt, and no names."""

from _s13 import page

from chb.figlib import FULL, figure, photo


@figure("s13-05-seven-flames", size=(FULL, 2.1), kind="photograph",
        alt="Seven photographs in a row, with the letters A to G. Each shows the same gas burner in the dark, and a thin rod that reaches into its blue flame. Over the rod the flame is crimson in A, "
            "bright yellow in B, lilac in C, orange in D, red in E, very pale green in F and green in G.")
def seven(c):
    page(c, FULL, 2.1)
    row = (photo.read("photos/flame-lithium"), photo.read("photos/flame-sodium"), photo.read("photos/flame-potassium"), photo.read("photos/flame-calcium"),
           photo.read("photos/flame-strontium"), photo.read("photos/flame-barium"), photo.read("photos/flame-copper-sulfate"))
    step = 2.54 * FULL / 7
    for i, img in enumerate(row):
        photo.show(c, img, step - 0.1, at=(i * step, 5.2), credit=False)
        c.text(((i + 0.5) * step - 0.05, 0.75), rf"\strut \textbf{{{'ABCDEFG'[i]}}}", gap=0)
    c.text((0, 0.3), "Photographs: S k y r, Wikimedia Commons, CC BY 4.0, cut to the flame", pos="right", gap=0, size="small", color="mutedtext")
