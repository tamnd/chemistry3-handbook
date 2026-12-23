/* F5, chapter 4: one curve, the fading of a dye, in a window whose upper and lower end the reader moves. The still twin is figs/F5/f5-04-place.py. */
chbFigure("stretch-the-window", (function () {
  var W = 460, H = 270, X0 = 66, X1 = 430, Y0 = 34, Y1 = 214;
  function fade(t) { return 0.2217 * Math.exp(-0.01628 * t); }
  function step(span) {
    var list = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5];
    for (var i = 0; i < list.length; i++) if (span / list[i] <= 6.001) return list[i];
    return 1;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = 100 * (fade(5) - fade(60)) / (v.hi - v.lo);
      return { fall: 100 * (1 - fade(60) / fade(5)), share: share, say: share < 35 ? "flat" : share > 60 ? "steep" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = step(v.hi - v.lo), i, y, x, pts = "";
      function px(s) { return X0 + (X1 - X0) * s / 60; }
      function py(a) { return Y1 - (Y1 - Y0) * (a - v.lo) / (v.hi - v.lo); }
      function num(a, n) { var s = a.toFixed(n); return vi ? s.replace(".", ",") : s; }
      out += '<path d="M' + X0 + " " + (Y0 - 8) + "V" + Y1 + "H" + (X1 + 8) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>';
      for (i = Math.ceil(v.lo / d - 1e-6); i * d <= v.hi + 1e-6; i++) {
        y = py(i * d);
        out += '<path d="M' + X0 + " " + y.toFixed(1) + 'h-5" stroke="currentColor" stroke-width="1"/><text x="' + (X0 - 9) + '" y="' + (y + 4).toFixed(1) + '" font-size="13" text-anchor="end" fill="currentColor">' + num(i * d, 2) + "</text>";
      }
      for (i = 0; i <= 60; i += 20) {
        x = px(i);
        out += '<path d="M' + x.toFixed(1) + " " + Y1 + 'v5" stroke="currentColor" stroke-width="1"/><text x="' + x.toFixed(1) + '" y="' + (Y1 + 20) + '" font-size="13" text-anchor="middle" fill="currentColor">' + i + "</text>";
      }
      for (i = 5; i <= 60; i++) pts += (i > 5 ? "L" : "M") + px(i).toFixed(1) + " " + py(fade(i)).toFixed(1);
      out += '<path d="' + pts + '" fill="none" stroke-width="2.8" style="stroke:color-mix(in srgb, #1D4ED8 76%, var(--ink, #1a1a1a))"/>';
      out += '<text x="' + (X0 + 8) + '" y="16" font-size="13" fill="currentColor">' + (vi ? "độ hấp thụ" : "absorbance") + "</text>";
      return out + '<text x="' + (X0 + X1) / 2 + '" y="258" font-size="13" text-anchor="middle" fill="currentColor">' + (vi ? "thời gian, s" : "time in s") + "</text>";
    },
  };
})());
