"""F4, Chapter 13, fig:wor-problem-abroad. An invented Polish packet for exr:wor-polish-packet, after wikidatalabels2026."""

from _f4_world import MARK, STRUT, page, tint

from chb.figlib import figure

W = 4.24


@figure("f4-13-problem-label-abroad", size=(W, 1.75), aspect="auto", kind="drawing",
        alt="A flat packet of effervescent tablets with three words in Polish under each other: kwas cytrynowy, wodorowęglan sodu, "
            "kwas L-askorbinowy.")
def problem_label_abroad(c):
    page(c, W, 1.75)
    c.rounded_rect(0.1, 0.1, 10.6, 4.3, 0.2, fill="white", color=MARK, width=1.2)
    c.rounded_rect(0.1, 3.3, 10.6, 4.3, 0.2, fill=tint(MARK, 0.8), color=MARK, width=1.2)
    c.text((5.35, 3.8), STRUT + r"\textbf{Skład}", color=MARK)
    for k, words in enumerate(("kwas cytrynowy", "wodorowęglan sodu", "kwas L-askorbinowy")):
        c.text((0.6, 2.65 - 0.9 * k), STRUT + words, pos="right", gap=0)
    for k, (x, y, r) in enumerate(((7.6, 1.55, 0.95), (9.1, 1.95, 0.95))):
        c.circle((x, y - 0.18), r, n=60, fill=tint(MARK, 0.55), color="muted", width=0.8)
        c.circle((x, y), r, n=60, fill="#FFF7ED", color="muted", width=0.9)
        if k:
            for u, v in ((-0.35, 0.3), (0.3, 0.42), (0.1, -0.1), (-0.4, -0.35), (0.45, -0.3)):
                c.circle((x + u, y + v), 0.05, n=16, fill="muted", color=None)
