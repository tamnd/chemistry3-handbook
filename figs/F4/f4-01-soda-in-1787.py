"""F4, Chapter 1, fig:nam-soda-1787. The lines for carbonate of soda on pages 167 and 168 of the Méthode of 1787."""

from _f4_names import page

from chb.figlib import WIDE, figure, photo


@figure("f4-01-soda-in-1787", size=(WIDE, 3.55), aspect="auto", kind="photograph",
        alt="Two cuts from a printed page of 1787. On the left the new name, Carbonate de soude, Carbonas sodae. On the right, "
            "after a brace, eleven old names, among them natrum or natron, base of sea salt, crystals of soda, chalky soda, "
            "aerated soda, and chalk of soda.")
def soda_in_1787(c):
    page(c, WIDE, 3.55)
    a, b = photo.read("photos/methode-1787-soda-1"), photo.read("photos/methode-1787-soda-2")
    w = 10.4
    photo.show(c, a, w * a.width / b.width, at=(0.2, 8.85), credit=False)
    photo.show(c, b, w, at=(0.2, 3.55), credit=False)
    c.text((0.2, 0.45), r"\strut Page 167, and the top of page 168. Public domain.", pos="right", gap=0, color="mutedtext")
