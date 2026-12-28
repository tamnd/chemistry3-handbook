"""E3, Chapter 7, fig:oil-weak-hydrogen. Oleic, linoleic and linolenic acid with the CH2 groups that stand between two double bonds."""

from _e3_07 import FAT, FAT_LIGHT, FULL, fatty, figure, page, patch, words


@figure("e3-07-weak-hydrogen", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Three fatty acids as bent chains with 18 carbon atoms. Oleic acid has one double bond and no mark. Linoleic acid has "
            "two double bonds and one yellow mark between them. Linolenic acid has three double bonds and two marks.")
def weak(c):
    page(c, FULL, 2.15)
    for name, x, y, weak_ones, middle in (("oleic", 0.75, 3.35, (), 2.35), ("linoleic", 5.15, 4.05, (11,), 6.75), ("linolenic", 9.45, 4.05, (11, 14), 11.2)):
        d, at = fatty(c, name, x, y, 0.3)
        for k in weak_ones:
            patch(c, at(k), FAT_LIGHT, 0.24, 0.0)
            words(c, at(k)[0], at(k)[1] - 0.5 if k == 11 else at(k)[1] + 0.5, r"CH\textsubscript{2}", color=FAT)
        words(c, middle, 5.05, f"{name} acid")
        n = len(weak_ones)
        words(c, middle, 0.45, ("no weak place", "one weak place", "two weak places")[n], color="mutedtext")
        assert d is not None
