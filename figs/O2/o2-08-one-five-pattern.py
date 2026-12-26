"""O2, Chapter 8, fig:mic-one-five. Three products of Michael additions, numbered from one C=O to the other."""

from _o2_08 import FULL, GIVE, TAKE, fields, figure, five, page, say, scene, tint

H = 1.95


@figure("o2-08-one-five-pattern", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three molecules side by side. In each the carbon atoms from one C=O to another C=O have the numbers 1 to 5. The part from the enone, 1 to 3, is blue, and the part of the giver with 4 and 5 is orange. A thick bond joins 3 and 4. The givers are diethyl propanedioate, pentane-2,4-dione and cyclohexanone.")
def pattern(c):
    page(c, FULL, H)
    names = ("from the diester", "from the dione", "from cyclohexanone")
    for b, which, words in zip(fields(c, 2.54 * H, 1, 3), ("diester", "dione", "ring"), names, strict=True):
        scene(c, b, "", words)
        five(c, which, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + 0.2, {"diester": 0.6, "dione": 0.68, "ring": 0.68}[which])
