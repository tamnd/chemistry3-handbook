"""P2, Chapter 5, fig:far-ammonia-share. Five hundred molecules at rest: how many of them are ammonia in three vessels."""

from _p2_05 import AMMONIA, ATM, LARSON, T0, constant, part_ammonia

from chb.figlib import FULL, figure

ROOT_450 = dict(LARSON)[450] / ATM                     # 1/bar
SCENES = ((part_ammonia(constant(AMMONIA, T0) ** 0.5, 1), "25 °C, 1 bar"), (part_ammonia(ROOT_450, 1), "450 °C, 1 bar"),
          (part_ammonia(ROOT_450, 200), "450 °C, 200 bar"))
assert [f"{100 * y:.2g}" for y, _w in SCENES] == ["94", "0.21", "24"]
NX, NY = 25, 20
COUNT = [round(NX * NY * y) for y, _w in SCENES]
assert COUNT == [469, 1, 121], COUNT


@figure("p2-05-ammonia-share", size=(FULL, 2.2), panels=3, kind="drawing",
        alt="Three fields of five hundred dots. At 25 degrees Celsius and 1 bar about 470 dots are coloured for ammonia. At 450 "
            "degrees and 1 bar one single dot is coloured. At 450 degrees and 200 bar about 120 dots are coloured, one quarter.")
def ammonia_share(*panels):
    for c, n, (y, words) in zip(panels, COUNT, SCENES, strict=True):
        c.view(-0.8, NX - 0.2, -0.8, NY - 0.2)
        for i in range(NX * NY):
            at = (i // NY, i % NY)
            c.path([(at[0] - 0.33, at[1] - 0.33), (at[0] + 0.33, at[1] - 0.33), (at[0] + 0.33, at[1] + 0.33), (at[0] - 0.33, at[1] + 0.33)],
                   closed=True, color=None, fill="#0F766E" if i < n else "#D6DBE1")
        c.caption = f"{words}: {n} of 500"
