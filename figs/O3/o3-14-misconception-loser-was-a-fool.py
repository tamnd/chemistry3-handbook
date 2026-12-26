"""O3, Chapter 14: misconception loser was a fool."""

from _o3_14_draw import FULL, page, A, B, frame, words, figure


@figure("o3-14-misconception-loser-was-a-fool", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two columns. Left, four points in which Brown was right: the factor shows no bridge, rate and product are one "
            "witness, a bridge may be a pass, and many other bridges were drawn too soon. Right, four things that came out of "
            "the doubt: ions that keep for days, a spectrum at 5 K, the test with one heavy hydrogen, and computed passes.")
def misconception_loser_was_a_fool(c):
    page(c, FULL, 2.8)
    for x, w, title, ink, rows_ in ((0.15, 6.4, "Brown was right:", A, ("The factor does not show a bridge.", "Rate and product are one witness.", "A bridge may be a pass (1962).", "Many bridges were drawn too soon.")),
                                   (6.9, 6.4, "It came out of the doubt:", B, ("cations that keep for days", "a spectrum at 5 K", "two forms weighed with one H", "passes and valleys computed"))):
        frame(c, x, 0.8, x + w, 6.9, ink, 0.95, 1.0)
        words(c, x + 0.3, 6.4, title, ink, "right")
        for k, t in enumerate(rows_):
            c.circle((x + 0.42, 5.35 - 1.1 * k), 0.08, fill=ink, color=ink, width=0.5)
            words(c, x + 0.7, 5.35 - 1.1 * k, t, pos="right")
    words(c, 6.73, 0.35, "He was wrong about the ion, and about the crowding under the cage.", "mutedtext")
