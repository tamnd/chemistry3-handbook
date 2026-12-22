"""F4, Chapter 11, fig:han-menthol-eight. The eight forms of menthol, each above its mirror image."""

from _f4_11 import GOOD, letter, note, page, tint
from _f4_skel import skeleton

from chb import molecule as mole
from chb.figlib import FULL, figure, molecules

COLOURS = "real"
NAMED = ((6, "1"), (5, "2"), (2, "5"))              # atom of the record, number in the name


def form(record, a, b, d):
    """The molecule of the record with these hands, on the same corners."""
    mol = mole.read(f"C[C{a}H]1CC[C{b}H]([C{d}H](C1)O)C(C)C")
    mol.xy = record.xy
    return mol


@figure("f4-11-menthol-eight", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Eight wedge drawings of the menthol skeleton in two rows. Upper row: (1R,2S,5R), (1S,2S,5R), (1S,2R,5R) and (1R,2R,5R). Below each "
            "is its mirror image with every wedge and every letter changed. The first, (1R,2S,5R), is marked as the one from peppermint.")
def menthol_eight(c):
    page(c, FULL, 3.3)
    record = molecules.structure("structures/menthol-1r2s5r.yaml")
    all_ = {}
    for a in ("@", "@@"):
        for b in ("@", "@@"):
            for d in ("@", "@@"):
                m = form(record, a, b, d)
                all_[tuple(letter(m, n) for n, _ in NAMED)] = m
    assert len(all_) == 8
    natural = tuple(letter(record, n) for n, _ in NAMED)
    assert natural == ("R", "S", "R")
    c.rounded_rect(0.1, 4.55, 3.35, 8.3, 0.15, color=GOOD, fill=tint(GOOD, 0.93), width=0.9)
    for k, up in enumerate((natural, ("S", "S", "R"), ("S", "R", "R"), ("R", "R", "R"))):
        down = tuple("S" if x == "R" else "R" for x in up)
        x = 1.72 + 3.34 * k
        for y, form_ in ((6.75, up), (2.45, down)):
            skeleton(c, all_[form_], (x, y), 0.62)
            note(c, (x, y - 1.8), "(" + ",".join(rf"{n}\emph{{{s}}}" for (_, n), s in zip(NAMED, form_)) + ")", "ink")
    c.segment((0.1, 4.33), (13.36, 4.33), color="accent", width=1.2, dash="dashed")
