"""I3, Chapter 7, Section 2: fig:oxa-no-oxygen, fig:oxa-band, fig:oxa-given, fig:oxa-check-number."""

from _i3 import EDGE, GIFT, OXYGEN, SHORE, bold, ce, page, say
from _i3_07 import NEW, OLD, data, graph, rows
from chb.figlib import FULL, figure, tint

BANDS = {r["added"]: [float(v) for v in r["band_per_cm"].split()] for r in data("bands.csv")}
START = BANDS["none"][0]


@figure("i3-07-no-oxygen-here", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three rows. Oxygen, hydrogen and iodomethane come to a metal. After each of them the oxidation number is two higher. Only the row of oxygen "
            "has oxygen in it.")
def nooxygen(c):
    page(c, FULL, 2.3)
    say(c, 1.9, 5.4, bold("comes"))
    say(c, 6.0, 5.4, bold("the metal then holds"))
    say(c, 9.65, 5.4, bold("number"))
    say(c, 12.0, 5.4, bold("oxygen in it?"))
    lines = ((ce("O2"), ce("O2") + ", counted as " + ce("O2^2-"), "yes"), (ce("H2"), "two H, each counted as " + ce("H^-"), "no"),
             (ce("CH3-I"), ce("CH3") + " and I, counted as " + ce("CH3^-") + " and " + ce("I^-"), "no"))
    for k, (a, b, o) in enumerate(lines):
        y = 4.2 - 1.5 * k
        c.rounded_rect(0.2, y - 0.6, 13.26, y + 0.6, 0.1, color=SHORE, width=0.9, fill=tint(OXYGEN, 0.88) if o == "yes" else "white")
        say(c, 1.4, y, a, size="large")
        c.arrow((2.15, y), (2.95, y), color=GIFT, width=1.6)
        say(c, 6.0, y, b)
        say(c, 9.65, y, r"$+2$", color=NEW, size="large")
        say(c, 12.0, y, o)


@figure("i3-07-band-goes-up", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="A dot for the band of carbon monoxide in each complex, on an axis from 1920 to 2160 per centimetre. Vaska's complex 1967. With another carbon monoxide "
            "1934 and 1988, the middle 1961. With oxygen 2015, heavy hydrogen 2034, hydrogen chloride 2046, iodomethane 2047, chlorine 2075. Free carbon monoxide 2143.")
def bands(c):
    page(c, FULL, 2.95)
    names = [("none", "nothing"), ("CO", ce("CO")), ("O2", ce("O2")), ("D2", ce("D2")), ("HCl", ce("HCl")), ("CH3I", ce("CH3I")), ("Cl2", ce("Cl2"))]
    X, _ = graph(c, (2.6, 1.2, 12.9, 6.7), (1920, 2160), (0, 1), (1950, 2000, 2050, 2100, 2150), (), "band of carbon monoxide in cm⁻¹")
    say(c, 0.15, 7.1, bold("what has come"), pos="right")
    c.segment((X(START), 1.2), (X(START), 6.7), color=OLD, width=0.9, dash="dashed")
    c.segment((X(2143), 1.2), (X(2143), 6.7), color=SHORE, width=0.9, dash="dashed")
    say(c, X(2143), 7.1, "free CO, 2143", color="mutedtext")
    say(c, X(START), 7.1, "before", color="mutedtext")
    for k, (key, word) in enumerate(names):
        y = 6.35 - 0.76 * k
        say(c, 1.35, y, word)
        v = BANDS[key]
        c.segment((2.6, y), (X(v[0]), y), color="light", width=0.6)
        if len(v) == 2:
            mean = sum(v) / 2
            c.segment((X(v[0]), y), (X(v[1]), y), color=OLD, width=1.2)
            for u in v:
                c.circle((X(u), y), 0.1, fill="white", color=OLD, width=1.4)
            c.circle((X(mean), y), 0.07, fill=OLD, color=OLD, width=1)
            say(c, X(v[1]) + 0.22, y, f"{v[0]:.0f} and {v[1]:.0f}, middle {mean:.0f}", pos="right")
            continue
        hue = OLD if key == "none" else NEW
        if key != "none":
            c.arrow((X(START), y), (X(v[0]) - 0.13, y), color=NEW, width=1.3)
        c.circle((X(v[0]), y), 0.1, fill=hue, color=hue, width=1)
        say(c, X(v[0]) + 0.22, y, f"{v[0]:.0f}", pos="right")


@figure("i3-07-how-much-was-given", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="For six partners two columns. The assigned change of the oxidation number is plus two for oxygen, heavy hydrogen, hydrogen chloride, iodomethane "
            "and chlorine, and zero for carbon monoxide. The shift of the band is 48, 67, 79, 80, 108 and minus 6 per centimetre.")
def given(c):
    page(c, FULL, 2.35)
    say(c, 3.9, 5.55, bold("assigned"))
    say(c, 9.7, 5.55, bold("measured: shift of the band in cm⁻¹"))
    for k, (key, two) in enumerate((("CO", 0), ("O2", 2), ("D2", 2), ("HCl", 2), ("CH3I", 2), ("Cl2", 2))):
        y = 4.85 - 0.82 * k
        shift = sum(BANDS[key]) / len(BANDS[key]) - START
        say(c, 1.2, y, ce(key))
        for j in range(two):
            c.rounded_rect(3.0 + 0.62 * j, y - 0.22, 3.55 + 0.62 * j, y + 0.22, 0.02, fill=tint(EDGE, 0.7), color=EDGE, width=0.8)
        say(c, 4.75, y, r"$+2$" if two else r"$0$")
        a, b = sorted((6.6, 6.6 + 0.05 * shift))
        c.rounded_rect(a, y - 0.22, b, y + 0.22, 0.02, fill=tint(NEW if shift > 0 else OLD, 0.45), color=NEW if shift > 0 else OLD, width=0.8)
        say(c, max(b, 6.6) + 0.2, y, rf"${shift:+.0f}$", pos="right")
    c.segment((6.6, 0.35), (6.6, 5.2), color="ink", width=0.9)


@figure("i3-07-check-oxidation-number", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table to fill. Iridium with two chlorine, one hydrogen, carbon monoxide and two phosphines. Rhodium with methyl, two carbon monoxide and three iodide, "
            "charge one minus. Platinum with two methyl and two phosphines. Rhodium with two hydrogen, chlorine and three phosphines. Three empty columns.")
def number(c):
    page(c, FULL, 1.75)
    rows(c, 0.2, 4.2, (4.6, 3.2, 2.8, 2.4), [
        ["complex", "oxidation number", "d electrons", "total"], [ce("IrHCl2(CO)(PPh3)2"), "_", "_", "_"], [ce("[Rh(CH3)(CO)2I3]^-"), "_", "_", "_"],
        [ce("Pt(CH3)2(PR3)2"), "_", "_", "_"], [ce("RhH2Cl(PPh3)3"), "_", "_", "_"]], h=0.76)
