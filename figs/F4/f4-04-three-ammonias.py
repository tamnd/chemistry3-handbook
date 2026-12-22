"""F4, Chapter 4, fig:cpx-three-ammonias. Ammonia, ammine and amine: three words and three meanings."""

from _f4_complex import centre
from _f4_ions import ion
from _f4_tags import COUNT, MARK, page, tag

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-three-ammonias", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Three boxes. Ammonia: the molecule NH3 on its own, with a free pair of electrons. Ammine, with two m: the same "
            "molecule beside a cobalt, held by this pair. Amine, with one m: methylamine, CH3NH2, where a carbon group has "
            "the place of one hydrogen.")
def three_ammonias(c):
    page(c, FULL, 2.1)
    for k in range(3):
        x = 0.1 + 4.5 * k
        c.rounded_rect(x, 0.1, x + 4.25, 5.2, 0.12, color="light", width=1.0)
    ion(c, "ammonia", 2.2, 3.55, bond=0.8)
    d = ion(c, "ammonia", 6.72, 3.1, bond=0.8)
    centre(c, (d.atom(1)[0], 4.6), "Co", 0.36)
    ion(c, "methylamine", 11.2, 3.55, bond=0.8)
    for k, parts in enumerate((("a", "mm", "onia"), ("a", "mm", "ine"), ("a", "m", "ine"))):
        widths = (0.36, 0.72 if len(parts[1]) == 2 else 0.45, 0.85 if k == 0 else 0.62)
        x = 2.22 + 4.5 * k - sum(widths) / 2
        for words, w, colour in zip(parts, widths, (None, MARK if len(parts[1]) == 2 else COUNT, None), strict=True):
            x = tag(c, x, 1.55, words, w, colour)
    for k, words in enumerate(("the molecule on its own", "the same, held by a metal", "carbon in place of an H")):
        c.text((2.22 + 4.5 * k, 0.85), r"\strut " + words, color="muted")
