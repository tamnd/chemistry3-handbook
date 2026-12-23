"""A2, Chapter 10, fig:crs-field. The strip with the tenth question; a list gives points and a map gives pairs."""

from _a2_10 import CARBON, CARBONS, FULL, GREY, HSQC, PROTON, PROTONS, STRUT, WIDE, figure, page, strip

PAIRS = ("aA", "bD", "dD", "cC", "hF", "iG", "fH", "eI", "gJ")


@figure("a2-10-field-what-is-joined", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="On top the strip of the fourteen questions, with what is joined in colour. Below two frames with the same nine rings for "
            "the proton signals a to i and the same ten filled circles for the carbon lines A to J. In the left frame, a list, nothing "
            "joins them. In the right frame, a map, nine green threads go from the rings to the circles, and B and E have none.")
def field(c):
    page(c, FULL, 3.3)
    strip(c, 0, WIDE, 8.34, 10)
    for k, words in enumerate(("a list gives points", "a map gives pairs")):
        x0 = 0.05 + 6.83 * k
        c.rounded_rect(x0, 0.05, x0 + 6.53, 5.85, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 3.26, 0.5), STRUT + words)
        up = {n: (x0 + 0.62 + 0.66 * j, 4.65) for j, n in enumerate(PROTONS)}
        low = {n: (x0 + 0.38 + 0.64 * j, 1.75) for j, n in enumerate(CARBONS)}
        if k:
            for a, b in PAIRS:
                c.segment(up[a], low[b], color=HSQC, width=1.6)
        for n, (x, y) in up.items():
            c.circle((x, y), 0.15, n=40, color=PROTON, fill="white", width=1.8)
            c.text((x, y + 0.48), STRUT + n, color=PROTON)
        for n, (x, y) in low.items():
            c.circle((x, y), 0.15, n=40, color=CARBON, fill=CARBON)
            c.text((x, y - 0.48), STRUT + n, color=CARBON)
