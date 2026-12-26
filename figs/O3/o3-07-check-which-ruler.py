"""O3, Chapter 7, fig:ham-check-ruler. Four reactions with a guest G in para; the rulers are not in the figure."""

from _o3_07 import FULL, OUT, PARA, figure, letter, page, ring, say


@figure("o3-07-check-which-ruler", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="Four molecules with a guest G in para. A: a chloride whose chlorine leaves with the pair, so that a plus stays beside the ring. "
            "B: a phenol that gives its proton away. C: an acid with a CH2 group between the ring and the acid group, which gives its proton "
            "away. D: an ester of benzoic acid that hydroxide attacks.")
def check_ruler(c):
    page(c, FULL, 2.2)
    rows = (("chloride", 1.55, ("loses chlorine", "with the pair")), ("phenol", 4.75, ("gives its", "proton")),
            ("far acid", 7.6, ("gives its", "proton")), ("ester-short", 11.2, ("hydroxide", "comes in")))
    for k, (side, x, words) in enumerate(rows):
        spot = {"chloride": 7, "phenol": 7, "far acid": 9, "ester-short": 7}[side]
        ring(c, side, x, 2.95, up=True, bond=0.58, anchor=1, para="G", colours={24: PARA} | ({spot: OUT} if side in ("phenol", "far acid") else {}))
        letter(c, x - 1.05, 5.1, "ABCD"[k])
        say(c, x, 0.78, words[0], "mutedtext")
        say(c, x, 0.34, words[1], "mutedtext")
