/* M3, chapter 4: one wire, its load and what each square millimetre bears. See figure.yaml. */
chbFigure("tou-force-to-stress", (function () {
  var W = 440, H = 290, E = 200000, LIMIT = 390, STEEL = "#4B5563", PULL = "#1D4ED8";
  function area(w) { return Math.PI * w * w / 4; }
  function bar(x) { return 236 + 180 * Math.min(x, 600) / 600; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.load * 9.81 / area(v.width);
      return { stress: s, strain: 100 * s / E, stretch: 2000 * s / E, say: s > LIMIT ? "beyond" : s > 200 ? "high" : "small" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], w = 7 * v.width, s = 13 * Math.cbrt(v.load), y = 170, r = 18 * v.width, i, j, a, d = 9, far;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="40" y="18" width="120" height="10" fill="' + STEEL + '" fill-opacity="0.45" stroke="' + STEEL + '"/>');
      out.push('<rect x="' + t.f2(100 - w / 2) + '" y="28" width="' + t.f2(w) + '" height="' + (y - 28) + '" fill="' + STEEL + '" fill-opacity="0.55" stroke="' + STEEL + '"/>');
      out.push('<path fill="' + PULL + '" fill-opacity="0.2" stroke="' + PULL + '" stroke-width="1.6" d="M' + t.f2(100 - s) + " " + y + "H" + t.f2(100 + s) + "L" + t.f2(100 + 1.35 * s) + " " + t.f2(y + 1.7 * s) + "H" + t.f2(100 - 1.35 * s) + 'Z"/>');
      out.push('<text class="num" x="100" y="' + t.f2(y + 0.85 * s + 5) + '" text-anchor="middle">' + v.load + " kg</text>");
      out.push('<circle cx="326" cy="92" r="' + t.f2(r) + '" fill="' + STEEL + '" fill-opacity="0.35" stroke="' + STEEL + '" stroke-width="1.6"/>');
      a = Math.min(4, 0.35 * Math.sqrt(m.stress / 3));
      far = Math.floor(r / d);
      for (i = -far; i <= far; i++) for (j = -far; j <= far; j++) if (Math.hypot(i, j) * d <= r - 4) out.push('<circle cx="' + (326 + d * i) + '" cy="' + (92 + d * j) + '" r="' + t.f2(a) + '" fill="' + PULL + '"/>');
      out.push('<text class="lab" x="326" y="172" text-anchor="middle">' + (vi ? "tiết diện " : "cross section ") + t.num(area(v.width), 2) + " mm²</text>");
      out.push('<rect x="236" y="206" width="180" height="14" fill="none" class="axis"/>');
      out.push('<rect x="236" y="206" width="' + t.f2(bar(m.stress) - 236) + '" height="14" fill="' + (m.stress > LIMIT ? "#B91C1C" : PULL) + '" fill-opacity="0.7"/>');
      out.push('<line class="axis" x1="' + bar(LIMIT) + '" y1="198" x2="' + bar(LIMIT) + '" y2="228"/>');
      out.push('<text class="num" x="236" y="240" text-anchor="middle">0</text><text class="num" x="' + bar(LIMIT) + '" y="240" text-anchor="middle">390</text><text class="num" x="416" y="240" text-anchor="middle">600</text>');
      out.push('<text class="lab" x="326" y="262" text-anchor="middle">' + (vi ? "ứng suất, MPa" : "stress, MPa") + "</text>");
      return out.join("");
    },
  };
})());
