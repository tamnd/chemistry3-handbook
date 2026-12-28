"""B2, Chapter 14, lab tokens."""

from _b2_14 import BLOOD, CARBON, GREY, ORGANS, page, tint, words

from chb.figlib import FULL, figure

H = 3.0


@figure("b2-14-lab-tokens", size=(FULL, H), kind="apparatus",
        alt="A sheet of paper with six fields. Blood in the middle holds five tokens G, liver three G, muscle four G, and fat eight tokens F. Brain and red cells are empty. Beside the sheet lie the other tokens and seven empty pieces.")
def f(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 0.2, 10.3, 7.4, 0.05, fill="white", color=GREY, width=1.2)

    def token(x, y, t):
        ink, fill = {"G": ("#A16207", "#FDE68A"), "F": (CARBON, "#D6D3D1"), "L": ("#1D4ED8", "#DBEAFE"), "K": ("#BE123C", "#FFE4E6")}[t]
        c.rounded_rect(x - 0.22, y - 0.22, x + 0.22, y + 0.22, 0.05, fill=fill, color=ink, width=1.0)
        words(c, x, y, t, ink)

    fields = (("liver", 0.45, 5.1, 4.9, "GGG"), ("muscle", 5.5, 5.1, 4.55, "GGGG"), ("blood", 0.45, 2.75, 9.6, "GGGGG"), ("fat", 0.45, 0.4, 4.0, "FFFFFFFF"), ("brain", 4.65, 0.4, 2.6, ""),
              ("red cells", 7.45, 0.4, 2.6, ""))
    for t, x, y, w, held in fields:
        ink = ORGANS.get({"fat": "fat tissue"}.get(t, t), BLOOD)
        c.rounded_rect(x, y, x + w, y + 2.1, 0.12, fill=tint(ink, 0.93), color=ink, width=1.2)
        words(c, x + 0.2, y + 1.75, t, ink, pos="right")
        for k, s in enumerate(held):
            token(x + 0.6 + 0.62 * (k % (5 if t == "fat" else 9)), y + 1.1 - 0.62 * (k // (5 if t == "fat" else 9)), s)
    for k, s in enumerate(("GGGG", "GGGG", "FFFF", "FFFF", "LLKK", "K")):
        for j, t in enumerate(s):
            token(11.1 + 0.55 * j, 6.5 - 0.62 * k, t)
    words(c, 11.95, 7.15, "apart")
    for k in range(7):
        c.rounded_rect(10.88 + 0.55 * (k % 4), 2.02 - 0.62 * (k // 4), 11.32 + 0.55 * (k % 4), 2.46 - 0.62 * (k // 4), 0.05, fill="white", color=GREY, width=0.9)
    words(c, 11.95, 0.75, "7 left over", GREY)
