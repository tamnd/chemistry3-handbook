"""F6, Chapter 7, fig:krl-lab-page. Seven lines of page 9 of the print, for the paper lab."""

from _f6_07 import FULL, GREY, MOLECULE, SHARE, figure, leaf, page, say


LINES = (("Hydrogen", "hydrogen"), ("Oxygen", "oxygen"), ("Hydrochloric Acid", "hydrogen chloride"), ("Water", "water"), ("Ammonia", "ammonia"),
         ("Carbonic Oxide", "carbon monoxide"), ("Carbonic Acid", "carbon dioxide"))


def parts(name):
    found = [(e, v) for e, rows in SHARE.items() for n, v in rows if n == name]
    assert abs(sum(v for _, v in found) - MOLECULE[name]) < 1e-9, name
    return ", ".join(f"{v:g} {e}" for e, v in found)


@figure("f6-07-milestone-table-of-1858", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A page with seven lines: the name, the weight of the molecule, and what is in it. Hydrogen 2. Oxygen 32. Hydrochloric "
            "Acid 36.5: 1 hydrogen, 35.5 chlorine. Water 18: 2 hydrogen, 16 oxygen. Ammonia 17: 3 hydrogen, 14 nitrogen. Carbonic "
            "Oxide 28: 16 oxygen, 12 carbon. Carbonic Acid 44: 32 oxygen, 12 carbon.")
def milestone_table_of_1858(c):
    page(c, FULL, 2.75)
    at = leaf(c, 0.05, 0.05, 13.4, 6.9, ["", ""] + [a for a, _ in LINES], source="page 9 of the print of 1858, in its English form", lead=0.6, size="normalsize")
    say(c, 6.3, at[1] - 0.05, ["one", "molecule"], color=GREY)
    say(c, 8.4, at[1] - 0.3, "weights in it", pos="right", color=GREY)
    for k, (_, name) in enumerate(LINES):
        say(c, 6.3, at[k + 3], f"{MOLECULE[name]:g}", size="normalsize")
        say(c, 8.4, at[k + 3], parts(name), pos="right", size="normalsize")
