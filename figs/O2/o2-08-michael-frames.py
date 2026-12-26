"""O2, Chapter 8, fig:mic-michael. The enolate of diethyl propanedioate goes to the far end of but-3-en-2-one."""

from _o2_08 import ET, ETS, FULL, GIVE, TAKE, fields, figure, move, page, piece, scene, step

H = 3.55
M = step("propanedioate-and-butenone")
WORDS = ["the base takes a proton from carbon", "the pair goes to the far end", "the new enolate takes a proton", "two C=O groups at 1 and 5"]
G, T = [(GIVE, 5, 4), (GIVE, 4, 8)], [(TAKE, 11, 12), (TAKE, 12, 13), (TAKE, 13, 15)]
CHANGE = [*ET, ("[CH3:20][CH2:21]", "[CH3:21]")]


@figure("o2-08-michael-frames", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four fields. 1, with the letter H: ethoxide takes a proton from the CH2 group of diethyl propanedioate. 2, with the letter E: the pair of the enolate, orange, goes to the CH2 end of but-3-en-2-one, blue, and the pairs of the enone move to its oxygen atom. "
            "3: a thick new bond joins the orange and the blue part, and the new enolate takes a proton from ethanol. 4: the product with three C=O groups.")
def michael(c):
    page(c, FULL, H)
    for k, b in enumerate(fields(c, 2.54 * H, 2, 2)):
        scene(c, b, k + 1, WORDS[k])
        piece(c, M, k + 1, (b[0] + b[2]) / 2 + 0.05, (b[1] + b[3]) / 2 + 0.2, change=CHANGE, names=ETS, shade=G + (T if k else []), new=[(4, 11)] if k > 1 else (),
              bond=0.72 if k in (0, 3) else 0.66, r=0.23)
        if k < 2:
            move(c, "HE"[k], b[2] - 0.4, b[3] - 0.4)
