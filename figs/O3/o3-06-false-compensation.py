"""O3, Chapter 6: false compensation."""

from _o3_06 import GREY, OFTEN, OUT, R, Eyring, axes, computed, math, np, page, words

from chb.figlib import FULL, figure


@figure("o3-06-false-compensation", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two graphs of the same ten invented esters. Left: enthalpy against entropy, and the ten points lie close to one line that rises. "
            "Right: enthalpy against the height at 25 degrees Celsius, and the ten points are scattered without a pattern.")
def false_compensation(c):
    page(c, FULL, 2.5)
    rng = np.random.default_rng(7)
    t = np.array([15.0, 25.0, 35.0])
    out = []
    for g in 85 + 0.6 * rng.standard_normal(10):                                       # all ten have the true enthalpy 60 kJ/mol
        kelvin = t + 273.15
        height = 60 + (g - 60) * kelvin / 298.15
        k = OFTEN * kelvin * np.exp(-1e3 * height / (R * kelvin)) * np.exp(0.05 * rng.standard_normal(3))
        e = Eyring((t, k))
        out.append((e.dh, e.ds, -R * 298.15 / 1e3 * (e.line(1 / 298.15) - math.log(OFTEN))))
    h, s, g = np.array(out).T
    assert np.corrcoef(h, s)[0, 1] > 0.95 and abs(np.corrcoef(h, g)[0, 1]) < 0.35, (np.corrcoef(h, s)[0, 1], np.corrcoef(h, g)[0, 1])
    left = axes(c, (1.6, 6.3, 1.2, 5.3), (-102, -66), (54, 66), [-100, -90, -80, -70], [55, 60, 65], "$\\Delta S^\\ddagger$, J/(mol K)", "$\\Delta H^\\ddagger$, kJ/mol")
    right = axes(c, (8.5, 13.2, 1.2, 5.3), (83, 87), (54, 66), [83, 84, 85, 86, 87], [55, 60, 65], "$\\Delta G^\\ddagger$ at 25 °C, kJ/mol", "$\\Delta H^\\ddagger$, kJ/mol")
    b, a = np.polyfit(s, h, 1)
    c.segment(left(s.min() - 2, a + b * (s.min() - 2)), left(s.max() + 2, a + b * (s.max() + 2)), color=OUT, width=1.0)
    c.segment(right(83, 60), right(87, 60), color=GREY, width=0.8, dash="dashed")
    words(c, *right(83.1, 60.75), "true value of all ten", "mutedtext", "right")
    for u, v, w in zip(h, s, g):
        computed(c, *left(v, u))
        computed(c, *right(w, u))
        assert 54 < u < 66 and -102 < v < -66 and 83 < w < 87
