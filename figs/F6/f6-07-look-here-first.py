"""F6, Chapter 7, fig:krl-look-first. Four lines of page 9, with the 1 of hydrogen marked."""

from _f6_07 import GREY, INK, MOLECULE, SLIP, figure, leaf, page, say, share


LINES = (("Hydrogen", "hydrogen", "hydrogen"), ("Hydrochloric Acid", "hydrogen chloride", "hydrogen"), ("Water", "water", "hydrogen"), ("Ammonia", "ammonia", "hydrogen"))


@figure("f6-07-look-here-first", size=(4.77, 2.3), aspect="auto", kind="drawing",
        alt="A page with four lines. Hydrogen, molecule 2, hydrogen in it 2. Hydrochloric acid, 36.5, and 1, with an orange ring "
            "around the 1. Water, 18 and 2. Ammonia, 17 and 3.")
def look_here_first(c):
    page(c, 4.77, 2.3)
    at = leaf(c, 0.05, 0.05, 12.05, 5.8, ["", ""] + [name for name, _, _ in LINES], source="page 9 of the print, in its English form", lead=0.72, size="normalsize")
    say(c, 6.2, at[1] - 0.05, ["one", "molecule"], color=GREY)
    say(c, 9.4, at[1] - 0.05, ["hydrogen", "in it"], color=GREY)
    for k, (_, now, element) in enumerate(LINES):
        say(c, 6.2, at[k + 3], f"{MOLECULE[now]:g}", size="normalsize")
        say(c, 9.4, at[k + 3], f"{share(element, now):g}", size="normalsize")
    assert share("hydrogen", "hydrogen chloride") == 1
    c.circle((9.4, at[4]), 0.34, n=40, color=SLIP, width=2.0)
    say(c, 9.95, at[4], "why 1?", pos="right", color=SLIP)
    assert INK
