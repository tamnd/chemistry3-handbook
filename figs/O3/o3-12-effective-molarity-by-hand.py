"""O3, Chapter 12: effective molarity by hand."""

from _o3_12_draw import FULL, page, ACID, CENTRE, GREY, words, figure


@figure("o3-12-effective-molarity-by-hand", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table with three rows. A model: 0.020 per second over 1.0 times ten to the minus four gives 200 moles per "
            "litre. Two pairs held in a double strand of DNA, 16 and 35 in ten to the minus seven per second, over 1.4 in the "
            "unit with litre per mole, give 11 and 25 moles per litre.")
def effective_molarity_by_hand(c):
    page(c, FULL, 2.35)
    heads = (("", 1.6), ("$k_\\mathrm{one}$ in 1/s", 5.0), ("$k_\\mathrm{two}$ in L/(mol s)", 8.6), ("EM in mol/L", 12.0))
    table = (("model", "0.020", "$1.0 \\times 10^{-4}$", "200", GREY), ("DNA, first pair", "$(16 \\pm 2) \\times 10^{-7}$", "$(1.4 \\pm 0.2) \\times 10^{-7}$", "11", ACID),
             ("DNA, second pair", "$(35 \\pm 2) \\times 10^{-7}$", "$(1.4 \\pm 0.2) \\times 10^{-7}$", "25", ACID))
    for t, x in heads:
        if t:
            words(c, x, 5.4, t)
    c.segment((0.3, 4.95), (13.3, 4.95), color="ink", width=1.0)
    for i, (name, one, both, em, ink) in enumerate(table):
        y = 4.35 - 1.05 * i
        if i % 2 == 0:
            c.polygon([(0.3, y - 0.5), (13.3, y - 0.5), (13.3, y + 0.5), (0.3, y + 0.5)], fill="#F3F4F6", color=None, layer=0)
        words(c, 0.5, y, name, ink, pos="right")
        words(c, 5.0, y, one)
        words(c, 6.75, y, "/", "mutedtext")
        words(c, 8.6, y, both)
        words(c, 10.55, y, "=", "mutedtext")
        words(c, 12.0, y, em, CENTRE)
    c.segment((0.3, 1.7), (13.3, 1.7), color="ink", width=0.8)
    words(c, 5.0, 1.2, "tied: one clock", "mutedtext")
    words(c, 8.6, 1.2, "free: a clock and a crowd", "mutedtext")
    words(c, 12.0, 1.2, "a crowd", CENTRE)
    words(c, 6.8, 0.5, "seconds cancel, and the concentration stays", "mutedtext")
