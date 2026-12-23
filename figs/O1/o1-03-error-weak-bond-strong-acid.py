"""O1, Chapter 3, fig:whe-weak-bond. The energy that tears a bond, beside the strength of the acid: one atom, and one column."""

from _o1_03 import POOR, bar, page, words
from _o1_numbers import BOND, PKA

from chb.figlib import FULL, figure

H = 2.95
ONE = [(r"$\mathrm{CH_4}$", BOND["methyl-H"], PKA["methane"][0]), (r"$\mathrm{CH_2{=}CH_2}$", BOND["vinyl-H"], PKA["ethene"][0]),
       (r"$\mathrm{HC{\equiv}CH}$", BOND["ethynyl-H"], PKA["ethyne"][0])]
COLUMN = [(r"$\mathrm{HF}$", 571, "$3.16$"), (r"$\mathrm{HI}$", 298, "below 0")]     # the energies are those of P2, Chapter 8
assert [r[1:] for r in ONE] == [(439, 60), (463, 44), (558, 25)]


@figure("o1-03-error-weak-bond-strong-acid", size=(FULL, H), kind="graph",
        alt="Bars for the energy that tears off one hydrogen atom. Above: methane 439, ethene 463, ethyne 558 kJ/mol, and beside them the pKa falls: 60, 44, 25. "
            "The strongest bond has the strongest acid. Below: HF 571 with pKa 3.16, and HI 298 with a pKa below 0. Here the weak bond has the strong acid.")
def weak(c):
    page(c, FULL, H)
    x0, one = 2.3, 0.0088
    words(c, x0, 7.1, "energy to tear the bond, in kJ/mol", "mutedtext", "right")
    words(c, 9.0, 7.1, r"$\mathrm{p}K_\mathrm{a}$", "mutedtext")
    for rows, top, note in ((ONE, 6.3, ("strongest bond,", "strongest acid")), (COLUMN, 2.5, ("weakest bond,", "strongest acid"))):
        for k, (f, e, p) in enumerate(rows):
            y = top - 0.95 * k
            last = k == len(rows) - 1
            words(c, x0 - 0.2, y, f, "ink", "left")
            bar(c, x0, x0 + one * e, y, 0.55, POOR if last else "#64748B")
            words(c, x0 + one * e + 0.15, y, f"{e}", "ink", "right")
            words(c, 9.0, y, p if isinstance(p, str) else f"{p:g}", POOR if last else "ink")
        words(c, 10.0, y + 0.25, note[0], POOR, "right")
        words(c, 10.0, y - 0.25, note[1], POOR, "right")
        c.segment((x0, y - 0.45), (x0, top + 0.45), color="ink", width=0.9)
    c.segment((0.3, 3.45), (12.9, 3.45), color="light", width=0.8)
    words(c, 10.0, 6.3, "one atom, carbon", "mutedtext", "right")
    words(c, 10.0, 2.75, "one column", "mutedtext", "right")
    words(c, x0, 0.55, "tearing gives one electron to each side; an acid leaves the whole pair behind", "mutedtext", "right")
