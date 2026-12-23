/* F5, chapter 4: two bars, 102 and 100, on an axis whose lower end the reader moves. The still twin is figs/F5/f5-04-truth.py. */
chbFigure("lift-the-floor", (function () {
  var W = 460, H = 270, X0 = 120, X1 = 350, Y0 = 34, Y1 = 224, TOP = 102.8;
  function step(span) {
    var list = [1, 2, 5, 10, 20];
    for (var i = 0; i < list.length; i++) if (span / list[i] <= 8.001) return list[i];
    return 50;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bars = (102 - v.floor) / (100 - v.floor);
      return { bars: bars, numbers: 102 / 100, say: v.floor === 0 ? "true" : bars < 1.1 ? "small" : bars < 2 ? "large" : "wild" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = step(TOP - v.floor), i, y;
      function py(a) { return Y1 - (Y1 - Y0) * (a - v.floor) / (TOP - v.floor); }
      [[102, 150, vi ? "mới" : "new", "#1D4ED8"], [100, 250, vi ? "cũ" : "old", "#6B7280"]].forEach(function (b) {
        y = py(b[0]);
        out += '<rect x="' + b[1] + '" y="' + y.toFixed(2) + '" width="70" height="' + (Y1 - y).toFixed(2) + '" fill="' + b[3] + '" fill-opacity="0.45" stroke="' + b[3] + '" stroke-width="1.4"/>';
        out += '<text x="' + (b[1] + 35) + '" y="' + (Y1 + 20) + '" font-size="13" text-anchor="middle" fill="currentColor">' + b[2] + " " + b[0] + "</text>";
      });
      out += '<path d="M' + X0 + " " + (Y0 - 8) + "V" + Y1 + "H" + X1 + '" fill="none" stroke="currentColor" stroke-width="1.2"/>';
      for (i = Math.ceil(v.floor / d); i * d <= 102; i++) {
        y = py(i * d);
        out += '<path d="M' + X0 + " " + y.toFixed(1) + 'h-5" stroke="currentColor" stroke-width="1"/><text x="' + (X0 - 9) + '" y="' + (y + 4).toFixed(1) + '" font-size="13" text-anchor="end" fill="currentColor">' + i * d + "</text>";
      }
      return out + '<text x="' + (X0 + 8) + '" y="16" font-size="13" fill="currentColor">' + (vi ? "tốc độ, cũ = 100" : "speed, old = 100") + "</text>";
    },
  };
})());
