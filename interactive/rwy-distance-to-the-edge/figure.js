/* T6, chapter 6: the hump and a vessel on it, for a Semenov number that the reader moves. See figure.yaml. */
chbFigure("rwy-distance-to-the-edge", (function () {
  var W = 460, H = 300, L = 46, R = 420, FOOT = 240, TOP = 40, WIDE = 4, HIGH = 0.5, EDGE = Math.exp(-1);
  function sx(x) { return L + (R - L) * x / WIDE; }
  function sy(p) { return FOOT - (FOOT - TOP) * p / HIGH; }
  function hump(x) { return x * Math.exp(-x); }
  function low(p) {
    var i, m, a = 0, b = 1;
    for (i = 0; i < 80; i++) { m = (a + b) / 2; if (hump(m) < p) a = m; else b = m; }
    return (a + b) / 2;
  }
  function high(p) {
    var i, m, a = 1, b = 40;
    for (i = 0; i < 80; i++) { m = (a + b) / 2; if (hump(m) > p) a = m; else b = m; }
    return (a + b) / 2;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { share: 100 * v.p / EDGE, n: v.p < EDGE ? 2 : 0, say: v.p > EDGE ? "none" : v.p > 0.25 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, x, d = "", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', ink = "stroke:var(--ink, #1a1a1a);";
      [0, 0.1, 0.2, 0.3, 0.4, 0.5].forEach(function (q) {
        out += '<line class="grid" x1="' + L + '" y1="' + t.f2(sy(q)) + '" x2="' + R + '" y2="' + t.f2(sy(q)) + '"/>';
        out += '<text class="num" x="' + (L - 6) + '" y="' + t.f2(sy(q) + 4) + '" text-anchor="end">' + (vi ? String(q).replace(".", ",") : q) + "</text>";
      });
      [0, 1, 2, 3, 4].forEach(function (q) { out += '<text class="num" x="' + t.f2(sx(q)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + q + "</text>"; });
      out += '<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>';
      for (i = 0; i <= 100; i++) { x = 0.04 * i; d += (i ? "L" : "M") + t.f2(sx(x)) + " " + t.f2(sy(hump(x))); }
      out += '<path d="' + d + '" fill="none" stroke-width="2.6" style="stroke:color-mix(in srgb, #B91C1C 78%, var(--ink, #1a1a1a))"/>';
      out += '<path d="M' + L + " " + t.f2(sy(v.p)) + "H" + R + '" fill="none" stroke-width="2.2" style="stroke:color-mix(in srgb, #1D4ED8 78%, var(--ink, #1a1a1a))"/>';
      if (v.p < EDGE) {
        x = low(v.p);
        out += '<path class="ref" d="M' + t.f2(sx(x)) + " " + t.f2(sy(v.p)) + "V" + FOOT + '"/>';
        out += '<circle r="6" cx="' + t.f2(sx(x)) + '" cy="' + t.f2(sy(v.p)) + '" stroke-width="2" style="' + ink + 'fill:var(--ink, #1a1a1a);fill-opacity:.45"/>';
        x = high(v.p);
        if (x <= WIDE) out += '<circle r="6" cx="' + t.f2(sx(x)) + '" cy="' + t.f2(sy(v.p)) + '" stroke-width="2" style="' + ink + 'fill:none"/>';
      }
      out += '<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "số Semenov" : "Semenov number") + "</text>";
      out += '<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "độ tăng nhiệt độ, theo bước" : "rise of the temperature, in steps") + "</text>";
      return out;
    }
  };
})());
