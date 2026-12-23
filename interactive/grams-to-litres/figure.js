/* S15, chapter 10: grams of a gas as a cube beside a chair, one scale for all; see figure.yaml. */
chbFigure("grams-to-litres", (function () {
  var W = 440, H = 270, MARK = "#0F6868", MOLE = 8.31446261815324 * 298.15 / 1e5 * 1000, GASES = [
    { en: "hydrogen, H₂", vi: "hydrogen, H₂", m: 2.016 },
    { en: "helium, He", vi: "helium, He", m: 4.003 },
    { en: "methane, CH₄", vi: "methane, CH₄", m: 16.04 },
    { en: "oxygen, O₂", vi: "oxygen, O₂", m: 32 },
    { en: "carbon dioxide, CO₂", vi: "carbon dioxide, CO₂", m: 44.01 },
  ];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.mass / GASES[v.gas - 1].m;
      return { moles: n, litres: n * MOLE, say: Math.abs(n - 1) < 0.02 ? "one" : n < 1 ? "less" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', floor = 214, k = 1.75;
      var edge = ' style="stroke:var(--ink, #1a1a1a)"', a = k * Math.cbrt(m.litres * 1000), d = 0.3 * a, x = 24;
      function word(x, y, words, more) { out += '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle"' + (more || "") + ">" + words + "</text>"; }
      function face(points, fill) { out += '<polygon points="' + points + '" fill="' + fill + '" stroke="' + MARK + '" stroke-width="1.4"/>'; }
      out += '<path d="M10 ' + floor + 'H430" fill="none" stroke-width="2"' + edge + "/>";
      face([x, floor - a, x + a, floor - a, x + a + d, floor - a - d, x + d, floor - a - d].join(" "), "#E6F0F0");
      face([x + a, floor, x + a + d, floor - d, x + a + d, floor - a - d, x + a, floor - a].join(" "), "#CFE1E1");
      face([x, floor, x + a, floor, x + a, floor - a, x, floor - a].join(" "), "#DCEAEA");
      [300, 300 + 40 * k].forEach(function (u, i) { var h = (i ? 90 : 45) * k; out += '<rect x="' + (u - 3) + '" y="' + (floor - h) + '" width="6" height="' + h + '" fill="#B98A5E" stroke="#1a1a1a" stroke-width="0.8"/>'; });
      out += '<rect x="295" y="' + (floor - 45 * k - 4) + '" width="' + (40 * k + 10) + '" height="8" rx="2" fill="#C99B6E" stroke="#1a1a1a" stroke-width="0.8"/>';
      out += '<rect x="' + (296 + 40 * k) + '" y="' + (floor - 90 * k) + '" width="9" height="48" rx="2" fill="#C99B6E" stroke="#1a1a1a" stroke-width="0.8"/>';
      word(150, 236, v.mass + " g " + (vi ? "" : "of ") + (vi ? GASES[v.gas - 1].vi : GASES[v.gas - 1].en));
      word(150, 258, t.num(m.litres, m.litres < 10 ? 2 : m.litres < 100 ? 1 : 0) + " L", ' font-size="16" style="fill:' + mix(MARK, 78) + '"');
      word(300 + 20 * k, 236, vi ? "ghế cao 45 cm" : "a seat at 45 cm");
      return out;
    },
  };
})());
