/* A3, chapter 5: ten photons of 347.5 nm go into ten molecules, and as many come back as light of 450 nm as the quantum yield says;
   see figure.yaml. */
chbFigure("yield-slider", (function () {
  var W = 460, H = 270, IN = "#7C3AED", GLOW = "#1D4ED8", HEAT = "#BE123C", GLASS = "#64748B", R = 9;
  // the place of each molecule, the direction of its photon in degrees, and its turn: the molecule with turn 1 shines first
  var M = [[176, 60, -100, 3], [228, 92, 60, 7], [282, 56, -60, 1], [334, 96, 50, 9], [386, 58, -40, 5],
    [178, 176, 110, 8], [230, 208, 60, 2], [282, 168, -70, 6], [334, 206, 65, 10], [388, 172, 40, 4]];
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function wave(t, x, y, deg, long, step, high, hex) {                    // a wavy line with a head
    var a = deg * Math.PI / 180, n = Math.round(long / step), d = "", i, s, u;
    for (i = 0; i <= 8 * n; i++) {
      s = long * i / (8 * n);
      u = high * Math.sin(Math.PI * i / 4);
      d += (i ? "L" : "M") + t.f2(x + s * Math.cos(a) - u * Math.sin(a)) + " " + t.f2(y + s * Math.sin(a) + u * Math.cos(a));
    }
    function P(p, q) { return t.f2(x + p * Math.cos(a) - q * Math.sin(a)) + " " + t.f2(y + p * Math.sin(a) + q * Math.cos(a)); }
    return '<path d="' + d + '" style="fill:none;stroke:' + ink(hex) + ';stroke-width:1.5"/><path d="M' + P(long + 7, 0) + "L" + P(long - 1, 3.5) + "L" + P(long - 1, -3.5) + 'Z" style="fill:' + ink(hex) + '"/>';
  }
  function rings(t, x, y, bright) {                                        // two flat rings that share a side
    var d = "", k, i, a;
    for (k = -1; k <= 1; k += 2) {
      for (i = 0; i < 6; i++) {
        a = Math.PI / 6 + i * Math.PI / 3;
        d += (i ? "L" : "M") + t.f2(x + k * 0.866 * R + R * Math.cos(a)) + " " + t.f2(y + R * Math.sin(a));
      }
      d += "Z";
    }
    return '<path d="' + d + '" style="fill:' + GLOW + ";fill-opacity:" + (bright ? 0.6 : 0.1) + ";stroke:" + ink(GLOW) + ';stroke-width:1.4"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(10 * v.yield);
      return { light: n, heat: 10 - n, energy: 10 * n * 347.5 / 450, say: n === 0 ? "none" : n === 10 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, p, k;
      out += '<rect x="130" y="14" width="300" height="230" style="fill:' + GLASS + ";fill-opacity:0.08;stroke:" + ink(GLASS) + ';stroke-width:2"/>';
      for (i = 0; i < 10; i++) out += wave(t, 14 + 8 * (i % 2), 34 + 20 * i, 0, 96 - 8 * (i % 2), 8, 3, IN);
      M.forEach(function (p) {
        if (p[3] <= m.light) {
          k = p[2] * Math.PI / 180;
          out += rings(t, p[0], p[1], true) + wave(t, p[0] + 14 * Math.cos(k), p[1] + 14 * Math.sin(k), p[2], 24, 12, 3, GLOW);
        } else {
          out += rings(t, p[0], p[1], false);
          for (i = -1; i <= 1; i++) out += '<path d="M' + (p[0] + 9 * i) + " " + (p[1] + 14) + 'q4 4 0 8q-4 4 0 8" style="fill:none;stroke:' + ink(HEAT) + ';stroke-width:1.4"/>';
        }
      });
      return out + text("lab", 66, 252, vi ? "10 photon vào" : "10 photons in");
    }
  };
})());
