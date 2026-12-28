/* T6, chapter 6: heat for each litre against the edge of a cube. The content is 20 degrees warmer than the air. See figure.yaml. */
chbFigure("rwy-grow-the-cube", (function () {
  var W = 460, H = 300, L = 46, R = 420, FOOT = 240, TOP = 40, WIDE = 32, HIGH = 32;
  function sx(a) { return L + (R - L) * a / WIDE; }
  function sy(q) { return FOOT - (FOOT - TOP) * q / HIGH; }
  function takes(a) { return 120 / a; }
  var RED = "stroke:color-mix(in srgb, #B91C1C 78%, var(--ink, #1a1a1a))", BLUE = "stroke:color-mix(in srgb, #1D4ED8 78%, var(--ink, #1a1a1a))";
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = v.q - takes(v.a);
      return { out: takes(v.a), size: v.a * v.a * v.a / 1000, meet: 120 / v.q, say: Math.abs(d) < 1e-9 ? "even" : d > 0 ? "warmer" : "colder" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, a, d = "", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = sx(v.a), y1 = sy(v.q), y2 = sy(m.out);
      [0, 10, 20, 30].forEach(function (q) {
        out += '<line class="grid" x1="' + L + '" y1="' + t.f2(sy(q)) + '" x2="' + R + '" y2="' + t.f2(sy(q)) + '"/>';
        out += '<text class="num" x="' + (L - 6) + '" y="' + t.f2(sy(q) + 4) + '" text-anchor="end">' + q + "</text>";
        out += '<text class="num" x="' + t.f2(sx(q)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + q + "</text>";
      });
      out += '<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>';
      for (i = 0; i <= 140; i++) { a = 4 + 0.2 * i; d += (i ? "L" : "M") + t.f2(sx(a)) + " " + t.f2(sy(takes(a))); }
      out += '<path class="ref" d="M' + t.f2(x) + " " + FOOT + "V" + (TOP - 4) + '"/>';
      out += '<path d="' + d + '" fill="none" stroke-width="2.4" style="' + BLUE + '"/>';
      out += '<path d="M' + L + " " + t.f2(y1) + "H" + R + '" fill="none" stroke-width="2.4" style="' + RED + '"/>';
      out += '<circle r="5.5" cx="' + t.f2(x) + '" cy="' + t.f2(y2) + '" stroke-width="2" style="fill:var(--paper, #fff);' + BLUE + '"/>';
      out += '<circle r="5.5" cx="' + t.f2(x) + '" cy="' + t.f2(y1) + '" stroke-width="2" style="fill:var(--paper, #fff);' + RED + '"/>';
      out += '<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "nhiệt cho mỗi lít, W" : "heat for each litre, W") + "</text>";
      out += '<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "cạnh của khối lập phương, cm" : "edge of the cube, cm") + "</text>";
      return out;
    }
  };
})());
