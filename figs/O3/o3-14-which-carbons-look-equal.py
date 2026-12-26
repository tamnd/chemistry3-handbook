"""O3, Chapter 14: which carbons look equal."""

from _o3_14_draw import FULL, page, ion, lines, tint, words, figure


@figure("o3-14-which-carbons-look-equal", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Three cages with coloured letters at the carbon atoms. Left, a hydrogen atom jumps from C3 to C2, and all seven "
            "atoms carry the letter a. In the middle the jump between C6, C1 and C2: atoms 1, 2 and 6 carry a, atoms 3, 5 and "
            "7 carry b, and atom 4 carries c. Right, C6 swings from C1 to C2: atoms 1 and 2 carry a, atoms 3 and 7 carry b, "
            "and 4, 5 and 6 carry c, d and e.")
def which_carbons_look_equal(c):
    page(c, FULL, 2.75)
    inks = {"a": "#0F6868", "b": "#B45309", "c": "#4C5FA8", "d": "#6B7280", "e": "#86198F"}
    for x, sets, say in ((2.2, "aaaaaaa", ["H jumps from C3 to C2:", "one kind"]), (6.75, "aabcbab", ["H jumps between C6, C1", "and C2: three kinds"]), (11.2, "aabcdeb", ["C6 swings from C1 to C2:", "five kinds"])):
        q = ion(c, "bridge", (x, 4.15), 1.05, names=" " * 7)
        for p, t in zip(q, sets, strict=True):
            c.circle(tuple(p), 0.24, fill=tint(inks[t], 0.82), color=inks[t], width=1.0, layer=6)
            words(c, *p, t, inks[t])
        lines(c, x, 0.95, say)
