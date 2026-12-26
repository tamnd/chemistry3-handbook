/* P6, chapter 13: how many places of a ring of four are full; see figure.yaml. */
chbFigure("p6-13-fill-the-surface", (function () {
  var W = 460, H = 400, X0 = 60, STEP = 84, BASE = 300, TALL = 240, BROWN = "#B45309", DARK = "#2B5C9E";
  var FULL = [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]];                  /* the places go round from the upper left one */
  function rings(v) {
    var b = v.bonus, x = Math.pow(10, v.power) / b;
    var w = [1, 4 * x, (4 * b + 2) * x * x, 4 * b * b * x * x * x, Math.pow(b * x, 4)], q = w.reduce(function (s, a) { return s + a; }, 0);
    return w.map(function (a) { return a / q; });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = rings(v), full = (p[1] + 2 * p[2] + 3 * p[3] + 4 * p[4]) / 4, say;
      if (v.bonus >= 5 && full >= 0.35 && full <= 0.65) say = "ends";
      else say = full < 0.5 - 1e-9 ? "low" : full > 0.5 + 1e-9 ? "high" : "half";
      return { press: Math.pow(10, v.power), share: 100 * full, half: 100 * p[2], say: say };
    },
    draw: function (v, m, t) {
      var svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      svg += '<line x1="30" y1="' + BASE + '" x2="' + (W - 20) + '" y2="' + BASE + '" stroke="#57606B" stroke-width="1.5"/>';
      rings(v).forEach(function (p, n) {
        var x = X0 + STEP * n, h = TALL * p;
        svg += '<rect x="' + (x - 26) + '" y="' + t.f2(BASE - h) + '" width="52" height="' + t.f2(h) + '" fill="#DDA97F" stroke="' + BROWN + '" stroke-width="1.5"/>';
        svg += '<text x="' + x + '" y="' + t.f2(BASE - h - 10) + '" text-anchor="middle" font-size="18" fill="' + BROWN + '">' + Math.round(100 * p) + " %</text>";
        [[-24, 0], [3, 0], [3, 27], [-24, 27]].forEach(function (d, i) {
          svg += '<rect x="' + (x + d[0]) + '" y="' + (BASE + 24 + d[1]) + '" width="21" height="21" fill="' + (FULL[n].indexOf(i) >= 0 ? DARK : "#FFFFFF") + '" stroke="#6B7280" stroke-width="1.5"/>';
        });
      });
      return svg;
    }
  };
})());
