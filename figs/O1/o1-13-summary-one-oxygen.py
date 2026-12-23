"""O1, Chapter 13, fig:oxy-summary. An alcohol in the middle, seven ways out, and what each does to the bond C-O."""

from _o1_13 import HAND, RIGHT, TURNED, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.6
KEEP, GONE, TWO = HAND, TURNED, RIGHT
WAYS = ((1.75, 7.0, "$\\mathrm{RCH_2{-}O^-}$", "alkoxide", "strong base", KEEP),
        (1.75, 4.6, "$\\mathrm{RCH_2{-}O{-}R'}$", "ether", "base, then R'X", KEEP),
        (1.75, 2.2, "$\\mathrm{RCH_2{-}OTs}$", "tosylate", "tosyl chloride", KEEP),
        (6.73, 8.05, "$\\mathrm{RCH{=}O}$", "aldehyde or ketone", "oxidant", TWO),
        (11.7, 7.0, "$\\mathrm{RCH_2{-}Br}$", "bromide", "HBr or PBr$_3$", GONE),
        (11.7, 4.6, "$\\mathrm{RCH_2{-}Cl}$", "chloride", "SOCl$_2$", GONE),
        (11.7, 2.2, "$\\mathrm{C{=}C}$", "alkene", "acid and heat", GONE))
assert len(WAYS) == 7


@figure("o1-13-summary-one-oxygen", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle an alcohol. To the left, blue, the bond between carbon and oxygen stays: alkoxide with a strong base, ether with a base and then a partner, tosylate with tosyl chloride. To "
            "the top, teal, it becomes a double bond: aldehyde or ketone with an oxidant. To the right, red, it breaks: bromide, chloride, and alkene with acid and heat.")
def summary(c):
    page(c, FULL, H)
    mx, my = 6.73, 4.6
    for x, y, tex, name, helper, ink in WAYS:
        c.rounded_rect(x - 1.55, y - 0.62, x + 1.55, y + 0.62, 0.12, fill=tint(ink, 0.92), color=ink, width=0.9)
        c.text((x, y + 0.24), tex)
        words(c, x, y - 0.27, name, ink)
        side = 0 if x == mx else 1 if x > mx else -1
        p = (mx + 1.2 * side, my + (0.75 if side == 0 else 0.25 * (y - my)))
        q = (x - 1.6 * side, y - (0.67 if side == 0 else 0))
        c.path([p, q], color=ink, width=1.3, arrow="->")
        if side == 0:
            words(c, mx + 0.12, 5.75, helper, "mutedtext", "right")
        else:
            dx, dy = {7.0: (1.4, 2.0) if side < 0 else (1.7, 2.15), 4.6: (2.3, 0.3), 2.2: (1.35, -1.9)}[y]
            words(c, mx + side * dx, my + dy, helper, "mutedtext")
    c.rounded_rect(mx - 1.15, my - 0.7, mx + 1.15, my + 0.7, 0.16, fill=tint("accent", 0.8), color="accent", width=1.4)
    c.text((mx, my + 0.22), "$\\mathrm{RCH_2{-}OH}$")
    words(c, mx, my - 0.3, "an alcohol")
    for x, said, ink in ((1.75, "C-O stays", KEEP), (6.73, "C-O becomes C=O", TWO), (11.7, "C-O breaks", GONE)):
        c.rounded_rect(x - 1.55, 0.25, x + 1.55, 0.85, 0.1, fill=tint(ink, 0.75), color=None, layer=FILL)
        words(c, x, 0.55, said, ink)
