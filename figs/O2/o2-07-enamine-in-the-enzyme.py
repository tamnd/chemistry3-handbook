"""O2, Chapter 7, fig:ald-enamine. The aldol in the pocket of aldolase: lysine makes an iminium ion, then an enamine, and this attacks the aldehyde."""

from _o2_07 import FULL, GIVE, TAKE, band, chain, fields, figure, move, page, piece, say, scene, step

H = 3.6
ONE, TWO = step("lysine-adds-to-ketone"), step("enamine-of-lysine-and-aldehyde")
NAMES = {4: "R", 2: "Lys", 9: "Enz", 12: "T"}
WORDS = ["lysine adds, then water leaves", "a base takes the alpha proton", "the enamine attacks", "proton traffic", "water sets the lysine free"]


@figure("o2-07-enamine-in-the-enzyme", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Five fields and a key. 1: the NH2 of a lysine attacks the C=O of an orange ketone. 2: the iminium ion; a group of the enzyme takes the alpha proton, and the pair goes to the bond beside N plus. "
            "3: the enamine; its pair attacks the C=O carbon of a blue aldehyde. 4: the new thick bond; O minus takes a proton from the enzyme. 5: the finished sugar piece with OH and C=O, and the free NH2 of the lysine. Key: R and T are the ends that carry the phosphate groups.")
def pocket(c):
    page(c, FULL, H)
    box = fields(c, 2.54 * H, 3, 2, gap=0.1)
    for k, b in enumerate(box[:5]):
        x, y = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + 0.24
        scene(c, b, k + 1, WORDS[k])
        if k == 0:
            piece(c, ONE, 1, x, y, names=NAMES, shade=[(GIVE, 5, 3)], bond=0.62, r=0.2)
            move(c, "A", b[2] - 0.4, b[3] - 0.4)
        elif k < 4:
            piece(c, TWO, k, x, y, names=NAMES, shade=[(GIVE, 5, 3)] + ([(TAKE, 10)] if k > 1 else []), new=[(10, 5)] if k == 3 else (), bond=0.6,
                  letters=(10,) if k == 2 else (), r=0.2)
            if k < 3:
                move(c, "HE"[k - 1], b[2] - 0.4, b[3] - 0.4)
        else:
            _, at = chain(c, "T C(O) | C(O) C(=O) R", x - 0.9, y, 0.68, r=0.22)
            band(c, [at(2)], TAKE, 0.22)
            say(c, x + 1.35, y, "+")
            say(c, x + 1.7, y, r"$\mathrm{H_2N{-}Lys}$", "ink", "right")
    b = box[5]
    x, y = b[0] + 0.35, b[3] - 0.55
    for words in (r"R is $\mathrm{CH_2{-}O{-}P}$,", r"T is $\mathrm{CH(OH){-}CH_2{-}O{-}P}$,", "Enz is a group of the enzyme.", "P is a phosphate group."):
        say(c, x, y, words, "mutedtext", "right")
        y -= 0.52
