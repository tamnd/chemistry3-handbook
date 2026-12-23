/* P3, chapter 3: the trace of 27 January 1913, its two lines, and the step between them at a time that the reader slides. The two
   grey areas are those of the rule of Dickinson. See figure.yaml. */
chbFigure("p3-bomb-trace", (function () {
  var W = 440, H = 280, L = 40, R = 428, T = 20, B = 244, HEAT = "#BE123C", STOCK = "#475569";
  var KELVIN = 10.1035, R0 = 28.227, JOULE = 72985;
  /* seconds after 2:44:10, and the resistance in ohm */
  var DATA = [[0, 28.227], [12, 28.2272], [21, 28.2274], [34, 28.2276], [46, 28.2278], [456, 28.235], [468, 28.2352], [481, 28.2354], [492, 28.2356], [503, 28.2358],
    [533, 28.24], [538, 28.25], [568, 28.3], [597, 28.35], [627, 28.4], [656, 28.45], [685, 28.5], [714, 28.55], [745, 28.6], [773, 28.65], [804, 28.7], [822, 28.73],
    [923, 28.7435], [952, 28.7434], [1010, 28.74333], [1070, 28.74326], [1130, 28.74317], [1190, 28.74305], [1910, 28.74192], [1970, 28.74183], [2030, 28.74175]];
  var P = DATA.map(function (d) { return [d[0] / 60, (d[1] - R0) * KELVIN]; });
  function fit(pts) {
    var n = pts.length, x = 0, y = 0, u = 0, w = 0;
    pts.forEach(function (p) { x += p[0] / n; y += p[1] / n; });
    pts.forEach(function (p) { u += (p[0] - x) * (p[1] - y); w += (p[0] - x) * (p[0] - x); });
    return function (t) { return y + u / w * (t - x); };
  }
  var FIRST = fit(P.slice(0, 10)), LAST = fit(P.slice(24)), LO = P[9][0], HI = P[24][0];
  function curve(t) {
    for (var i = 1; i < P.length; i++) if (t <= P[i][0]) return P[i - 1][1] + (P[i][1] - P[i - 1][1]) * (t - P[i - 1][0]) / (P[i][0] - P[i - 1][0]);
    return P[P.length - 1][1];
  }
  function area(f, g, a, b) {
    var s = 0, i, n = 1000;
    for (i = 0; i < n; i++) { var u = a + (b - a) * (i + 0.5) / n; s += (f(u) - g(u)) * (b - a) / n; }
    return s;
  }
  function X(t) { return L + (R - L) * t / 20; }
  function Y(k) { return B - (B - T) * k / 5.6; }
  function between(f, g, a, b) {
    var i, up = [], down = [];
    for (i = 0; i <= 60; i++) { var u = a + (b - a) * i / 60; up.push(X(u).toFixed(1) + "," + Y(f(u)).toFixed(1)); down.unshift(X(u).toFixed(1) + "," + Y(g(u)).toFixed(1)); }
    return '<polygon points="' + up.concat(down).join(" ") + '" fill="' + STOCK + '" fill-opacity="0.28"/>';
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function straight(f, a, b) {
    return '<line x1="' + X(a).toFixed(1) + '" y1="' + Y(f(a)).toFixed(1) + '" x2="' + X(b).toFixed(1) + '" y2="' + Y(f(b)).toFixed(1) + '" stroke-width="1.6" stroke-dasharray="6 4" style="' + ink("stroke", STOCK) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rise = LAST(v.tm) - FIRST(v.tm), one = area(curve, FIRST, LO, v.tm), two = area(LAST, curve, v.tm, HI);
      return { one: one, two: two, rise: rise, cap: JOULE / rise, say: Math.abs(one - two) < 0.3 ? "equal" : one < two ? "early" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = X(v.tm), y0 = Y(FIRST(v.tm)), y1 = Y(LAST(v.tm)), k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      for (k = 1; k <= 5; k++) out += '<line class="grid" x1="' + L + '" y1="' + Y(k) + '" x2="' + R + '" y2="' + Y(k) + '"/>';
      for (k = 0; k <= 5; k++) out += '<text class="num" x="' + (L - 6) + '" y="' + (Y(k) + 4) + '" text-anchor="end">' + k + "</text>";
      for (k = 0; k <= 20; k += 5) out += '<line class="axis" x1="' + X(k) + '" y1="' + B + '" x2="' + X(k) + '" y2="' + (B + 4) + '"/><text class="num" x="' + X(k) + '" y="' + (B + 16) + '" text-anchor="middle">' + k + "</text>";
      out += '<line class="axis" x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '"/><line class="axis" x1="' + L + '" y1="' + B + '" x2="' + L + '" y2="' + T + '"/>';
      out += between(curve, FIRST, LO, v.tm) + between(LAST, curve, v.tm, HI) + straight(FIRST, 0, 14.5) + straight(LAST, 8.5, 20);
      P.forEach(function (p) { if (p[0] <= 20) out += '<circle cx="' + X(p[0]).toFixed(1) + '" cy="' + Y(p[1]).toFixed(1) + '" r="3" style="' + ink("fill", STOCK) + '"/>'; });
      out += '<line x1="' + x.toFixed(1) + '" y1="' + (y0 - 6).toFixed(1) + '" x2="' + x.toFixed(1) + '" y2="' + (y1 + 6).toFixed(1) + '" stroke-width="3" style="' + ink("stroke", HEAT) + '"/>';
      [[y0, -9], [y1, 9]].forEach(function (e) {
        out += '<polygon points="' + x.toFixed(1) + "," + e[0].toFixed(1) + " " + (x - 5).toFixed(1) + "," + (e[0] + e[1]).toFixed(1) + " " + (x + 5).toFixed(1) + "," + (e[0] + e[1]).toFixed(1) + '" style="' + ink("fill", HEAT) + '"/>';
      });
      return out + '<text class="num" x="' + L + '" y="12">' + (vi ? "tăng so với số đo đầu tiên, K" : "above the first reading, K") + '</text><text class="num" x="' + (L + R) / 2 + '" y="' + (H - 4) + '" text-anchor="middle">' +
        (vi ? "thời gian, phút" : "time in minutes") + "</text>";
    },
  };
})());
