/* T6, chapter 5: the S, the line of a chosen feed, and the steady states at the crossings. See figure.yaml. */
chbFigure("hys-warm-the-feed", (function () {
  var W = 460, H = 300, L = 46, R = 420, FOOT = 240, TOP = 40, T0 = 255, T1 = 455, HIGH = 130;
  function sx(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function sy(q) { return FOOT - (FOOT - TOP) * q / HIGH; }
  function made(t) { var k = Math.exp(-80000 / 8.314 * (1 / t - 1 / 350)); return 120 * k / (1 + k); }
  function gap(t, feed) { return made(t) - (t - feed); }
  function states(feed) {
    var out = [], i, j, a, b, m, n = 3000, h = 121 / n, up;
    for (i = 0; i < n; i++) {
      a = feed - 0.01 + i * h; b = a + h;
      if (gap(a, feed) * gap(b, feed) < 0) {
        up = gap(a, feed) > 0;
        for (j = 0; j < 50; j++) { m = (a + b) / 2; if ((gap(m, feed) > 0) === up) a = m; else b = m; }
        out.push((a + b) / 2);
      }
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = states(v.feed);
      return { n: s.length, low: s[0], high: s[s.length - 1], say: s.length === 3 ? "three" : s[0] < 350 ? "cold" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, d = "", end, s = states(v.feed), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [0, 40, 80, 120].forEach(function (q) {
        out += '<line class="grid" x1="' + L + '" y1="' + t.f2(sy(q)) + '" x2="' + R + '" y2="' + t.f2(sy(q)) + '"/>';
        out += '<text class="num" x="' + (L - 6) + '" y="' + t.f2(sy(q) + 4) + '" text-anchor="end">' + q + "</text>";
      });
      [260, 300, 340, 380, 420].forEach(function (q) { out += '<text class="num" x="' + t.f2(sx(q)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + q + "</text>"; });
      out += '<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>';
      for (i = 0; i <= 100; i++) d += (i ? "L" : "M") + t.f2(sx(T0 + 2 * i)) + " " + t.f2(sy(made(T0 + 2 * i)));
      out += '<path d="' + d + '" fill="none" stroke-width="2.6" style="stroke:color-mix(in srgb, #B91C1C 78%, var(--ink, #1a1a1a))"/>';
      end = Math.min(128, T1 - v.feed);
      out += '<path d="M' + t.f2(sx(v.feed)) + " " + FOOT + "L" + t.f2(sx(v.feed + end)) + " " + t.f2(sy(end)) + '" fill="none" stroke-width="2.2" style="stroke:color-mix(in srgb, #1D4ED8 78%, var(--ink, #1a1a1a))"/>';
      s.forEach(function (q, j) {
        var shaky = s.length === 3 && j === 1;
        out += '<circle r="6" cx="' + t.f2(sx(q)) + '" cy="' + t.f2(sy(q - v.feed)) + '" stroke-width="2" style="stroke:var(--ink, #1a1a1a);fill:' + (shaky ? "none" : "var(--ink, #1a1a1a);fill-opacity:.45") + '"/>';
      });
      out += '<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "nhiệt, theo K" : "heat, in K") + "</text>";
      out += '<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "nhiệt độ của bình, K" : "temperature of the tank, K") + "</text>";
      return out;
    }
  };
})());
