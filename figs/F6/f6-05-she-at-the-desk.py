"""F6, Chapter 5, fig:tpo-desk. A print after the drawing of Marie-Anne Paulze Lavoisier of an experiment on breathing. Wellcome Collection, CC BY 4.0."""

from _f6_05 import figure, page, photo

COLOURS = "real"


@figure("f6-05-she-at-the-desk", size=(4.77, 3.36), aspect="auto", kind="photograph",
        alt="A grey print of a large room with shelves full of jars. At the left edge a person bends down to a vessel. A man sits "
            "with a mask on his face, and a tube leads away from it. Two men stand beside him, and a third one leans over a tub "
            "with a glass bell. At the right a woman sits at a small table with a pen in her hand and turns her head to the others.")
def she_at_the_desk(c):
    page(c, 4.77, 3.36)
    photo.show(c, photo.read("photos/lavoisier-respiration-wellcome"), 2.54 * 4.77 - 0.02, (0.01, 8.52), credit=False)
