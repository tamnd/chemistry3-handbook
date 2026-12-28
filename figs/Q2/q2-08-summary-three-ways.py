"""Q2, Chapter 8, fig:sur-three-waters-one-page. Three kinds of water with what each one knows, what it misses, and its error."""
from _q2_08 import FULL, SEA, card, figure, ion, lines, math, page, sea, water


@figure("q2-08-summary-three-ways", size=(FULL, 3.4), kind="drawing",
        alt="Three columns. Smooth body: knows how water answers a field; misses hydrogen bonds; error 2.5 to 4 kJ/mol for a neutral molecule and 17 for an ion. Some molecules: knows the bonds that you place; misses their motion; the error shows as the line that wanders with the number of molecules. Full box: knows motion and mean; it costs a billion calculations; two boxes of water differed by 49 kJ/mol.")
def chart(c):
    page(c, FULL, 3.4)
    cols = (("smooth body", ("how water answers", "a field"), ("hydrogen bonds", ""), ("neutral: 2.5 to 4", "ion: 17")),
            ("some molecules", ("hydrogen bonds where", "you place them"), ("their motion", ""), ("the line wanders", "with their number")),
            ("full box", ("motion, and the mean", "over many shapes"), ("cheap answers", ""), ("two boxes of water", "were 49 apart")))
    for i, (name, a, b, d) in enumerate(cols):
        x = 2.25 + 4.48 * i
        card(c, x - 2.15, 0.1, x + 2.15, 8.5)
        lines(c, x, 8.1, name)
        for y, head, w in ((4.75, "knows", a), (3.2, "misses", b), (1.65, "error, kJ/mol" if i != 1 else "error", d)):
            lines(c, x, y, head, color="muted", size="footnotesize")
            lines(c, x, y - 0.42, *w, step=0.42, size="footnotesize")
        y = 6.45
        if i < 2:
            sea(c, x - 1.75, y - 1.2, x + 1.75, y + 1.2, k=0.75)
        c.circle((x, y), (0.42, 1.08, 0.01)[i], color=SEA if i < 2 else None, fill="white", width=0.9)
        if i == 2:
            c.path([(x - 1.75, y - 1.2), (x + 1.75, y - 1.2), (x + 1.75, y + 1.2), (x - 1.75, y + 1.2)], color="muted", width=0.8, closed=True)
            for u, v, t in ((-1.4, 0.85, 20), (-1.4, 0, 200), (-1.4, -0.85, 90), (1.4, 0.85, 250), (1.4, -0.05, 120), (1.4, -0.85, 160)):
                water(c, (x + u, y + v), t, 0.36)
        ion(c, (x, y), 0.3, "-")
        for k in range(6 if i else 0):
            t = math.radians(60 * k + 30)
            water(c, (x + 0.76 * math.cos(t), y + 0.76 * math.sin(t)), 60 * k + 210, 0.36)
