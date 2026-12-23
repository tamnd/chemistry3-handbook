"""S13, Chapter 5, fig:fla-tubes-as-letters. Five gases in glass tubes, each bent into the symbol of its gas."""

from _s13 import page

from chb.figlib import FULL, figure, photo


@figure("s13-05-tubes-as-letters", size=(FULL, 1.5), kind="photograph",
        alt="Five photographs of glowing glass tubes in the dark, bent into letters. He is pale pink, Ne is orange red, Ar is violet, Kr is whitish with a pink edge, and Xe is blue white.")
def tubes(c):
    page(c, FULL, 1.5)
    step = 2.54 * FULL / 5
    for i, (el, name) in enumerate((("he", "helium"), ("ne", "neon"), ("ar", "argon"), ("kr", "krypton"), ("xe", "xenon"))):
        photo.show(c, photo.read(f"photos/tube-{el}"), step - 0.1, at=(i * step + 0.05, 3.76), credit=False)
        c.text(((i + 0.5) * step, 0.82), rf"\strut {name}", gap=0)
    c.text((1.27 * FULL, 0.3), "Photographs: Pslawinski, CC BY-SA 2.5, made smaller", gap=0, size="small", color="mutedtext")
