"""O3, preface: two drawings of one change, and what each of them foretells."""

from _o3_14_draw import CENTRE, FULL, GREY, IN, OUT, A, B, box, figure, page, tag, tint, two, words


def ball(c, x, y, ink, r=0.22, text=""):
    c.circle((x, y), r, fill=tint(ink, 0.72), color=ink, width=1.1)
    if text:
        words(c, x, y, text, ink)


@figure("o3-00-two-pictures-one-question", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Two frames with the same beginning and the same end. In model A a blue ball touches the green ball while the orange ball still "
            "holds on, all in one step. In model B the orange ball goes away first, the green ball is alone with a plus sign, and then the blue ball comes. Model A "
            "foretells: more of the blue partner makes it faster. Model B foretells: more of the blue partner changes hardly anything. "
            "A box under both asks: what would prove you wrong? Then look.")
def two_pictures(c):
    page(c, FULL, 2.65)
    left, right = two(c, 0.1, 2.6, 13.35, 4.0, ("", ""))
    for (x, y, w, h), letter, ink, title, tells in ((left, "A", A, "in one step", ("More of the blue partner:", "faster")), (right, "B", B, "one after the other", ("More of the blue partner:", "hardly a change"))):
        tag(c, letter, x + 0.45, y + h - 0.45)
        words(c, x + 0.9, y + h - 0.45, title, ink, "right")
        m = y + 2.35
        ball(c, x + 0.38, m, IN)
        ball(c, x + 1.0, m, CENTRE)
        ball(c, x + 1.44, m, OUT)
        c.arrow((x + 1.78, m), (x + 2.18, m), color="ink", width=0.9)
        s = x + w / 2
        if letter == "A":
            for d, colour in ((-0.58, IN), (0.58, OUT)):
                c.segment((s + 0.22 * d / 0.58, m), (s + 0.36 * d / 0.58, m), color=GREY, width=1.2, dash="dashed")
                ball(c, s + d, m, colour)
            ball(c, s, m, CENTRE)
        else:
            ball(c, s - 0.3, m, CENTRE, text="$+$")
            ball(c, s + 0.45, m + 0.42, OUT)
        c.arrow((x + w - 2.18, m), (x + w - 1.78, m), color="ink", width=0.9)
        ball(c, x + w - 1.44, m, IN)
        ball(c, x + w - 1.0, m, CENTRE)
        ball(c, x + w - 0.38, m, OUT)
        c.segment((x + 0.3, y + 1.5), (x + w - 0.3, y + 1.5), color="muted", width=0.6)
        words(c, s, y + 1.05, tells[0])
        words(c, s, y + 0.52, r"\textbf{" + tells[1] + "}", ink)
    b = box(c, 6.78, 0.75, 8.2, 1.1, ["What would prove you wrong?", "Then look."], strong=True)
    for x, y, w, _ in (left, right):
        s = 6.78 + (1 if x > 6 else -1) * 2.6
        c.arrow((s, y - 0.1), (s, b[1] + b[3] / 2 + 0.08), color=GREY, width=1.0)
