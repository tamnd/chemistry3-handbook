/* T6, chapter 6: the invented cube of 10 cm with a wall whose temperature the reader moves. See figure.yaml. */
chbFigure("rwy-warmer-wall", (function () {
  var W = 460, H = 300, L = 46, R = 420, FOOT = 240, TOP = 40, T0 = 294, T1 = 340, HIGH = 20, REACH = 22, BAR = 80000 / 8.314, SLOPE = 0.6;
  function sx(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function sy(q) { return FOOT - (FOOT - TOP) * q / HIGH; }
  function made(t) { return Math.exp(-BAR * (1 / t - 1 / 300)); }
  function halve(f, a, b) {
    var i, m, up = f(a) > 0;
    for (i = 0; i < 80; i++) { m = (a + b) / 2; if ((f(m) > 0) === up) a = m; else b = m; }
    return (a + b) / 2;
  }
  /* where the curve is as steep as the line; the last wall is that of the line through this point */
  var STEEP = halve(function (t) { return made(t) * BAR / (t * t) - SLOPE; }, 280, 360), LAST = STEEP - made(STEEP) / SLOPE;
  function states(w) {
    var f = function (t) { return made(t) - SLOPE * (t - w); };
    return f(STEEP) < 0 ? [halve(f, w, STEEP), halve(f, STEEP, 400)] : [];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = states(v.w);
      return { n: s.length, left: LAST - v.w, say: s.length ? (LAST - v.w < 2 ? "near" : "two") : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, a, top = REACH, d = "", s = states(v.w), end = v.w + top / SLOPE, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [0, 5, 10, 15, 20].forEach(function (q) {
        out += '<line class="grid" x1="' + L + '" y1="' + t.f2(sy(q)) + '" x2="' + R + '" y2="' + t.f2(sy(q)) + '"/>';
        out += '<text class="num" x="' + (L - 6) + '" y="' + t.f2(sy(q) + 4) + '" text-anchor="end">' + q + "</text>";
      });
      [300, 310, 320, 330].forEach(function (q) { out += '<text class="num" x="' + t.f2(sx(q)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + q + "</text>"; });
      out += '<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>';
      for (i = 0; i <= 120; i++) { a = T0 + 0.3 * i; if (made(a) <= REACH) d += (i ? "L" : "M") + t.f2(sx(a)) + " " + t.f2(sy(made(a))); }
      out += '<path d="' + d + '" fill="none" stroke-width="2.6" style="stroke:color-mix(in srgb, #B91C1C 78%, var(--ink, #1a1a1a))"/>';
      end = Math.min(end, T1);
      out += '<path d="M' + t.f2(sx(v.w)) + " " + FOOT + "L" + t.f2(sx(end)) + " " + t.f2(sy(SLOPE * (end - v.w))) + '" fill="none" stroke-width="2.2" style="stroke:color-mix(in srgb, #1D4ED8 78%, var(--ink, #1a1a1a))"/>';
      s.forEach(function (q, j) {
        out += '<circle r="6" cx="' + t.f2(sx(q)) + '" cy="' + t.f2(sy(made(q))) + '" stroke-width="2" style="stroke:var(--ink, #1a1a1a);fill:' + (j ? "none" : "var(--ink, #1a1a1a);fill-opacity:.45") + '"/>';
      });
      out += '<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "nhiệt cho mỗi lít, W" : "heat for each litre, W") + "</text>";
      out += '<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "nhiệt độ, K" : "temperature, K") + "</text>";
      return out;
    }
  };
})());
