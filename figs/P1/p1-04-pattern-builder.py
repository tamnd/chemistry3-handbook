"""P1, Chapter 4, fig:nuc-pattern-builder. The patterns of three molecules, the still picture of interactive/pattern-builder."""

from _p1_04 import BR, CL, lines_of, pattern

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MOLECULES = ((r"$\mathrm{Cl_2}$", [CL, CL], 72), (r"$\mathrm{Br_2}$", [BR, BR], 160), ("BrCl", [BR, CL], 116))
WANT = (["57.5", "36.7", "5.9"], ["25.7", "50.0", "24.4"], ["38.4", "49.7", "11.9"])


@figure("p1-04-pattern-builder", size=(FULL, 2.2), aspect="auto", panels=3, share=False, kind="spectrum",
        alt="Three mass spectra, each with three lines two units apart. Chlorine, at 70, 72 and 74: 57.5, 36.7 and 5.9 "
            "percent. Bromine, at 158, 160 and 162: 25.7, 50.0 and 24.4 percent. Bromine chloride, at 114, 116 and 118: "
            "38.4, 49.7 and 11.9 percent.")
def pattern_builder(*panels):
    for c, (name, atoms, mid), want in zip(panels, MOLECULES, WANT, strict=True):
        got = pattern(atoms)
        assert [f"{100 * x:.1f}" for x in got.values()] == want and list(got) == [mid - 2, mid, mid + 2]
        c.caption = name
        pl.plot_frame(c, mid - 3.4, mid + 3.4, 0, 72, x="", y="", xticks=tuple(got), yticks=())
        lines_of(c, got)
