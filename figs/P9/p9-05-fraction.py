"""P9, Chapter 5: the opening and the fraction with its small print."""

from _p9_05 import (
    BACK,
    FILL,
    FULL,
    GLASS,
    GREY,
    INK,
    KJ_NM,
    LIGHT,
    MARK,
    REACT,
    SCALES,
    UNKNOWN,
    WHO,
    WRONG,
    W,
    bend,
    bold,
    card,
    figure,
    flask,
    lamp,
    lines,
    molecule,
    page,
    ray,
    stream,
    taken,
    tint,
    words,
)


@figure("p9-05-opening-three-answers", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Three laboratory benches side by side. On each a closed lamp box sends a violet ray through a glass cell with acetone vapour to a detector. Below "
            "them stand three yields for 248 nm: 0.37, 0.45 and 0.535.")
def opening(c):
    page(c, 2.55)
    words(c, W / 2, 6.15, "How many whole acetyl radicals for each photon of 248 nm?")
    wide = W / 3
    for k, (value, (color, _)) in enumerate(SCALES.items()):
        x0 = k * wide + 0.12
        x1 = x0 + wide - 0.24
        card(c, x0, 0.12, x1, 5.72, color, 0.95)
        c.polygon([(x0 + 0.2, 2.35), (x1 - 0.2, 2.35), (x1 - 0.2, 2.55), (x0 + 0.2, 2.55)], fill="#D6B58A", color=INK, width=0.9)
        for u in (x0 + 0.45, x1 - 0.45):
            c.segment((u, 2.35), (u, 1.95), color=INK, width=2.2)
        lamp(c, x0 + 1.12, 3.5, 0.7)
        c.segment((x0 + 0.7, 2.55), (x0 + 0.7, 3.2), color=INK, width=1.6)
        a, b = x0 + 1.55, x1 - 1.05
        c.rounded_rect(a, 3.05, b, 3.95, 0.1, fill=tint(GLASS, 0.88), color=GLASS, width=1.4, layer=FILL)
        for u, v in ((0.2, 0.3), (0.42, 0.68), (0.62, 0.28), (0.82, 0.62)):
            molecule(c, a + u * (b - a), 3.05 + v * 0.9 + (0.03 if v > 0.5 else -0.08), r=0.08)
        c.segment(((a + b) / 2, 2.55), ((a + b) / 2, 3.05), color=INK, width=1.6)
        ray(c, (x0 + 1.24, 3.5), (x1 - 0.82, 3.5), width=1.8)
        c.rounded_rect(x1 - 0.78, 3.15, x1 - 0.2, 3.85, 0.06, fill="#374151", color=INK, width=1.0, layer=FILL)
        c.segment((x1 - 0.49, 2.55), (x1 - 0.49, 3.15), color=INK, width=1.6)
        if k == 0:                                         # each bench is a little different: a second detector above, a gauge, a pipe
            c.rounded_rect((a + b) / 2 - 0.35, 4.35, (a + b) / 2 + 0.35, 4.85, 0.06, fill="#374151", color=INK, width=1.0, layer=FILL)
            c.segment(((a + b) / 2, 3.95), ((a + b) / 2, 4.35), color=INK, width=1.2)
        elif k == 1:
            c.circle(((a + b) / 2, 4.65), 0.33, fill="white", color=INK, width=1.1)
            c.segment(((a + b) / 2, 4.65), ((a + b) / 2 + 0.18, 4.82), color=WRONG, width=1.2)
            c.segment(((a + b) / 2, 3.95), ((a + b) / 2, 4.32), color=INK, width=1.6)
        else:
            c.path([(a + 0.3, 3.95), (a + 0.3, 4.6), (x1 - 0.8, 4.6)], color=INK, width=1.6)
            c.path([(b - 0.3, 3.95), (b - 0.3, 4.3), (x1 - 0.8, 4.3)], color=INK, width=1.6)
            c.rounded_rect(x1 - 0.8, 4.15, x1 - 0.2, 4.78, 0.06, fill="#D1D5DB", color=INK, width=1.0, layer=FILL)
        words(c, (x0 + x1) / 2, 5.38, WHO[value], color=color)
        c.text(((x0 + x1) / 2, 1.2), bold(f"{value:g}"), size="huge", color=color, gap=0)
        words(c, (x0 + x1) / 2, 0.45, "for each photon")


@figure("p9-05-three-views-a-yield", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a violet ray enters a flask and a thinner one leaves it. What is there: ten discs, four have taken a photon and two of these have become "
            "green squares; one photon passes through. What we write: the yield is 2 divided by 4, which is 0.5.")
def views(c):
    page(c, 2.5)
    wide = W / 3
    for k, title in enumerate(("What you see", "What is there", "What we write")):
        card(c, k * wide + 0.08, 0.1, (k + 1) * wide - 0.08, 5.65, GREY, 0.96)
        words(c, (k + 0.5) * wide, 6.0, bold(title))
    x = wide / 2
    flask(c, x, 1.9, 1.45)
    ray(c, (0.25, 2.65), (x - 0.95, 2.65), width=4.0)
    ray(c, (x + 0.95, 2.65), (wide - 0.25, 2.65), width=1.6)
    lines(c, x, 1.2, ["light goes in,", "and some comes out"])
    x0 = wide
    places = [(0.75, 4.7, "excited"), (1.65, 5.0, "rest"), (2.6, 4.75, "changed"), (3.6, 5.05, "rest"), (1.15, 3.85, "rest"), (2.1, 4.05, "excited"), (3.2, 4.0, "rest"),
              (0.8, 3.0, "changed"), (2.75, 2.95, "rest"), (3.7, 3.1, "rest")]
    for u, v, state in places:
        molecule(c, x0 + u, v, state, 0.17)
    assert [sum(p[2] == s for p in places) for s in ("changed", "excited")] == [2, 2]
    ray(c, (x0 + 0.2, 3.45), (x0 + wide - 0.2, 3.45))
    words(c, x0 + wide / 2, 2.5, "a photon that passes", color=LIGHT)
    for v, state, what in ((1.95, "rest", "took no photon"), (1.4, "excited", "took one, is unchanged"), (0.85, "changed", "took one and changed")):
        molecule(c, x0 + 0.42, v, state, 0.12)
        words(c, x0 + 0.72, v, what, "right")
    x = 2.5 * wide
    c.text((x, 4.45), r"$\Phi = \dfrac{\text{changed}}{\text{took a photon}}$", gap=0)
    c.text((x, 3.0), r"$\Phi = \dfrac{2}{4} = 0.50$", gap=0, size="normalsize")
    lines(c, x, 1.6, ["The photon that passed", "stands nowhere", "in this fraction."])


@figure("p9-05-four-words-of-a-yield", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A sentence in the middle says: for light of 490 nm the yield of the glow is 0.55 for each absorbed photon, against fluorescein with 0.90. Lines lead from four of "
            "its parts to four cards: the event, the wavelength, the photons, the reference.")
def four(c):
    page(c, 2.45)
    card(c, 0.1, 2.5, W - 0.1, 3.75, INK, 1.0, 1.2, fill="white")
    words(c, 1.5, 3.35, "The yield is 0.55")
    row = [(4.05, "of the glow", REACT), (6.0, "at 490 nm", LIGHT), (8.35, "for absorbed photons", UNKNOWN), (11.6, "against fluorescein, 0.90", "#A16207")]
    for x, t, color in row:
        words(c, x, 3.35, t, color=color)
    words(c, 8.8, 2.83, "an invented result with its small print", color=GREY)
    cards = [(0, 5.0, "the event", ["What was counted?", "a glow, a broken", "molecule, a product"], REACT, 4.05), (1, 5.0, "the wavelength", ["Which photon?", "Another colour can", "give another yield."], LIGHT, 6.0),
             (2, 1.3, "the photons", ["absorbed ones,", "not those that", "left the lamp"], UNKNOWN, 8.35), (3, 1.3, "the reference", ["What counted the", "photons, and with", "which yield?"], "#A16207", 11.6)]
    for k, _, title, rows, color, x in cards:
        up = k % 2 == 0
        x0 = min(max(x - 1.6, 0.1), W - 3.35)
        y0 = 4.15 if up else 0.08
        card(c, x0, y0, x0 + 3.25, y0 + 1.98, color, 0.92)
        words(c, x0 + 1.62, y0 + 1.68, bold(title), color=color)
        lines(c, x0 + 1.62, y0 + 1.2, rows, 0.42)
        c.segment((x, 3.55 if up else 3.13), (x, 4.15 if up else 2.06), color=color, width=1.0)


@figure("p9-05-three-fractions", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="A violet stream of 2.0 mmol of photons comes from the left. In the flask 1.37 mmol are taken and 0.63 mmol pass. Of the stream that was taken 0.40 mmol lead to product and 0.97 mmol to "
            "heat. Beside it stand three numbers: 0.29 for the photons that were taken, 0.20 for those that were sent, 0.13 for the energy.")
def fractions(c):
    page(c, 2.6)
    sent, product = 2.0, 0.40
    share = float(taken(0.50))
    light = sent * share
    assert (round(share, 3), round(light, 2), round(product / light, 2), product / sent) == (0.684, 1.37, 0.29, 0.2)
    energy = product * 120 / (light * KJ_NM / 450)
    assert round(energy, 2) == 0.13
    k = 1.2                                                # centimetres for a millimole
    y = 4.2
    stream(c, [(0.1, y), (3.0, y)], [k * sent] * 2)
    top, low = y + k * sent / 2, y - k * sent / 2
    passes, stays = k * (sent - light), k * light
    way = bend((3.0, top - passes / 2), (9.2, 5.95 - passes / 2))
    stream(c, way, [passes] * len(way))
    way = bend((3.0, low + stays / 2), (5.6, low + stays / 2))
    stream(c, way, [stays] * len(way), LIGHT, 0.35)
    good, lost = k * product, k * (light - product)
    way = bend((5.6, low + stays - good / 2), (9.2, 3.75))
    stream(c, way, [good] * len(way), REACT, 0.35)
    way = bend((5.6, low + lost / 2), (9.2, 1.6))
    stream(c, way, [lost] * len(way), GREY, 0.6)
    c.rounded_rect(3.0, 2.55, 5.6, 5.85, 0.15, color=GLASS, width=1.8, fill=None, layer=MARK)
    words(c, 1.5, y + 0.22, "sent")
    words(c, 1.5, y - 0.22, "2.0 mmol")
    words(c, 7.4, 5.55, "0.63 mmol pass")
    lines(c, 4.3, 3.98, ["taken", "1.37 mmol"])
    words(c, 9.3, 5.6, "to the wall behind", "right", GREY)
    words(c, 9.3, 3.95, bold("0.40 mmol of product"), "right", REACT)
    words(c, 9.3, 1.75, "heat, 0.97 mmol", "right", GREY)
    card(c, 9.25, 2.35, W - 0.1, 3.6, REACT, 0.93)
    lines(c, 9.4, 3.33, ["for each photon taken: 0.29", "for each photon sent: 0.20", "energy for energy: 0.13"], 0.38, pos="right")
    words(c, 4.3, 0.45, "invented numbers, light of 450 nm, absorbance 0.50", color=GREY)


@figure("p9-05-yield-is-no-efficiency", size=(FULL * 0.9, 2.5), aspect="auto", kind="graph",
        alt="Pairs of bars for light of 254, 365, 450 and 600 nm. The bar for photons is 0.90 each time. The bar for energy grows: 0.29, 0.41, 0.51 and 0.68.")
def efficiency(c):
    wide = 0.9 * W
    c.view(0, wide, 0, 6.35)
    x0, y0, high = 1.1, 1.35, 4.2
    for v in (0, 0.25, 0.5, 0.75, 1):
        y = y0 + high * v
        c.segment((x0 - (0.09 if v else 0), y), (wide - 0.2, y), color="#D1D5DB" if v else INK, width=0.5 if v else 0.9, layer=BACK)
        c.text((x0 - 0.16, y), f"{v:g}", pos="left", gap=0, size="footnotesize", tick=True)
    c.segment((x0, y0), (x0, y0 + high), color=INK, width=0.9)
    shares = [0.90 * 150 * nm / KJ_NM for nm in (254, 365, 450, 600)]
    assert [round(s, 2) for s in shares] == [0.29, 0.41, 0.51, 0.68]
    for k, (nm, s) in enumerate(zip((254, 365, 450, 600), shares, strict=True)):
        x = x0 + 0.55 + 2.75 * k
        for dx, v, color, fill in ((0, 0.90, LIGHT, tint(LIGHT, 0.6)), (0.95, s, INK, "#FCD34D")):
            c.polygon([(x + dx, y0), (x + dx + 0.85, y0), (x + dx + 0.85, y0 + high * v), (x + dx, y0 + high * v)], fill=fill, color=color, width=1.0)
            words(c, x + dx + 0.42, y0 + high * v + 0.22, f"{v:.2f}")
        words(c, x + 0.9, y0 - 0.32, f"{nm} nm")
        words(c, x + 0.9, y0 - 0.78, f"{KJ_NM / nm:.0f} kJ/mol", color=GREY)
    c.polygon([(2.3, 5.9), (2.6, 5.9), (2.6, 6.15), (2.3, 6.15)], fill=tint(LIGHT, 0.6), color=LIGHT, width=0.9)
    words(c, 2.75, 6.02, "share of the photons", "right")
    c.polygon([(6.9, 5.9), (7.2, 5.9), (7.2, 6.15), (6.9, 6.15)], fill="#FCD34D", color=INK, width=0.9)
    words(c, 7.35, 6.02, "share of the energy that is kept", "right")


@figure("p9-05-check-what-is-missing", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four notes. A: the yield of the glow is 0.62 at 490 nm. B: at 365 nm we found 0.30 for each photon from the lamp, against R. C: the yield is 0.45 for absorbed light of 254 nm, against R. "
            "D: we found 0.80 molecules of P for each photon absorbed, against R.")
def missing(c):
    page(c, 2.2)
    notes = {"A": ["The yield of the glow", "is 0.62 at 490 nm."],
             "B": ["At 365 nm we found 0.30 molecules of P", "for each photon from the lamp, against R."],
             "C": ["The yield is 0.45 for absorbed light", "of 254 nm, against R."],
             "D": ["We found 0.80 molecules of P", "for each photon absorbed, against R."]}
    for k, (name, rows) in enumerate(notes.items()):
        x0, y0 = 0.1 + (k % 2) * W / 2, 2.95 - 2.75 * (k // 2)
        x1 = x0 + W / 2 - 0.25
        c.polygon([(x0, y0), (x1, y0), (x1, y0 + 2.35), (x0, y0 + 2.35)], fill="#FBFAF5", color=GREY, width=0.9, layer=FILL)
        c.circle((x0 + 0.42, y0 + 1.93), 0.26, fill=INK, color=INK)
        words(c, x0 + 0.42, y0 + 1.93, bold(name), color="white")
        lines(c, (x0 + x1) / 2, y0 + 1.25, rows, 0.5)
