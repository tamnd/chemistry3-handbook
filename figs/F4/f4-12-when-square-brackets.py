"""F4, Chapter 12, fig:smi-square. Five atoms that need square brackets, and what each part inside means."""

from _f4_12 import MARK, mono, page, tint

from chb.figlib import FULL, figure
from chb.molecule import read

FIVE = (("[Na+]", "sodium ion", "a charge"), ("[OH-]", "hydroxide ion", "one H, one charge"), ("[Fe+3]", "iron(III) ion", "a charge of 3+"),
        ("[2H]", "deuterium", "mass number 2"), ("[Co]", "an atom of cobalt", "no hydrogen"))
READ = [read(s).atoms[0] for s, *_ in FIVE]
assert [(a.symbol, a.charge, a.h, a.isotope) for a in READ] == [("Na", 1, 0, 0), ("O", -1, 1, 0), ("Fe", 3, 0, 0), ("H", 0, 0, 2), ("Co", 0, 0, 0)]


@figure("f4-12-when-square-brackets", size=(FULL, 1.1), aspect="auto", kind="drawing",
        alt="Five cards. Na with a plus in square brackets: the sodium ion, a charge. O H minus: the hydroxide ion, a hydrogen and a charge. Fe plus 3: "
            "the iron(III) ion. 2 H: deuterium, the mass number 2. Co: an atom of cobalt, a metal with no hydrogen.")
def when_square_brackets(c):
    page(c, FULL, 1.1)
    for k, (smi, name, why) in enumerate(FIVE):
        x, w = 0.05 + 2.69 * k, 2.58
        c.rounded_rect(x, 0.1, x + w, 2.7, 0.12, fill=tint(MARK, 0.93), color=MARK, width=0.8)
        c.text((x + w / 2, 2.1), mono(smi), size="Large")
        c.text((x + w / 2, 1.2), rf"\strut {name}")
        c.text((x + w / 2, 0.55), rf"\strut {why}", color="mutedtext", size="footnotesize")
