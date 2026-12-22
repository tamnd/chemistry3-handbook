"""F4, Chapter 4, fig:cpx-ferrate. Six metals with their Latin names, from which the name in a negative complex comes."""

from _f4_tags import MARK, STRUT, page, tag

from chb.figlib import FULL, figure

METALS = (("Fe", "iron", "ferrum", "ferr", 0.75), ("Cu", "copper", "cuprum", "cupr", 0.9), ("Ag", "silver", "argentum", "argent", 1.15),
          ("Au", "gold", "aurum", "aur", 0.7), ("Pb", "lead", "plumbum", "plumb", 1.15), ("Sn", "tin", "stannum", "stann", 1.05))


@figure("f4-04-ferrate-family", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Six cards. Iron, Fe, Latin ferrum, becomes ferrate. Copper, cuprum, cuprate. Silver, argentum, argentate. Gold, "
            "aurum, aurate. Lead, plumbum, plumbate. Tin, stannum, stannate.")
def ferrate_family(c):
    page(c, FULL, 2.3)
    for k, (sym, name, latin, stem, w) in enumerate(METALS):
        assert latin.startswith(stem)
        x, y = 0.1 + 4.5 * (k % 3), 3.05 - 2.95 * (k // 3)
        c.rounded_rect(x, y, x + 4.25, y + 2.6, 0.1, color="light", width=1.0)
        c.rounded_rect(x + 0.2, y + 1.2, x + 1.35, y + 2.35, 0.06, fill="white", color="ink", width=1.0)
        c.label((x + 0.775, y + 1.78), rf"\mathrm{{{sym}}}", pos="center", size="Large")
        c.text((x + 1.65, y + 2.05), STRUT + name, pos="right", gap=0)
        c.text((x + 1.65, y + 1.5), rf"{STRUT}\textit{{{latin}}}", pos="right", gap=0, color="muted")
        u = tag(c, x + 1.65, y + 0.3, stem, w)
        tag(c, u, y + 0.3, "ate", 0.65, MARK)
