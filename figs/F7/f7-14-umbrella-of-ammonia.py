"""F7, Chapter 14, fig:flx-umbrella. The nitrogen atom goes through the plane of the three hydrogen atoms, which have numbers."""

from _f7_14 import H_FILL, NH, SAME, ammonia, around, model, page, spot3, tint

from chb.figlib import FULL, figure


@figure("f7-14-umbrella-of-ammonia", size=(FULL, 2.6), kind="molecule-3d",
        alt="Three pictures of ammonia with the numbers 1, 2 and 3 on the hydrogen atoms. The nitrogen atom is first above their plane, then in it, then below it. Seen from the side of the nitrogen atom, the numbers rise against the clock in the first picture and with the clock in the third.")
def through(c):
    page(c, FULL, 2.6)
    for k, (h, words) in enumerate(((0.381, "1, 2, 3 against the clock"), (0.0, "flat"), (-0.381, "1, 2, 3 with the clock"))):
        v = (28, 20, 1.28, (2.35 + 4.4 * k, 3.4))
        sheet = [spot3(p, v) for p in ((1.1, 1.1, 0), (1.1, -1.1, 0), (-1.1, -1.1, 0), (-1.1, 1.1, 0))]
        plate = (-9, lambda sheet=sheet: c.path([p for p, _ in sheet], closed=True, color="light", fill=tint(SAME, 0.75), opacity=0.4, width=0.8))
        model(c, v, ammonia(h), NH, ("", 1, 2, 3), H_FILL, 0.3, "N", more=[plate])
        c.text((v[3][0], 0.95), words, size="small")
        if h:
            c.text((v[3][0], 0.45), "seen from N", size="small", color="mutedtext")
        if k < 2:
            c.arrow((v[3][0] + 1.95, 4.6), (v[3][0] + 2.45, 4.6), width=1.6)
