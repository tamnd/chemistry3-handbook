/* P2, chapter 13: the map of total carbon and alkalinity. One slider brings gas, the other dissolves lime or makes a shell. The pH
   solves the charge balance with carbon, borate and water by bisection, with the constants of dickson2007 and jiang2015 for the mean
   water of the last ten trips (25.75 °C, salinity 35.00); see figure.yaml. The colours are those of the chapter. */
chbFigure("sea-map", (function () {
  var W = 400, H = 250, K1 = 1.4424960053903504e-6, K2 = 1.1117038655863411e-9, KB = 2.5776120724164445e-9, KW = 6.482409574874262e-14, BT = 0.0004157884647552558;
  var C0 = 2002.225, A0 = 2304.7, OM = 0.01592353250341701;   // OM: Omega for one µmol/kg of carbonate
  var X0 = 48, X1 = 350, Y0 = 208, Y1 = 22, CL = 1880, CH = 2160, AL = 2180, AH = 2430;

  // the alkalinity in µmol/kg of a water with total carbon c and the amount h of protons
  function alk(c, h) {
    return c * (K1 * h + 2 * K1 * K2) / (h * h + K1 * h + K1 * K2) + 1e6 * (BT * KB / (KB + h) + KW / h - h);
  }
  function pH(c, a) {
    var lo = 2, hi = 12, i, m;
    for (i = 0; i < 60; i++) { m = (lo + hi) / 2; if (alk(c, Math.pow(10, -m)) < a) lo = m; else hi = m; }
    return lo;
  }
  function carbonate(c, p) { var h = Math.pow(10, -p); return c * K1 * K2 / (h * h + K1 * h + K1 * K2); }
  var P0 = pH(C0, A0), Y00 = carbonate(C0, P0);

  function X(c) { return X0 + (X1 - X0) * (c - CL) / (CH - CL); }
  function Y(a) { return Y0 - (Y0 - Y1) * (a - AL) / (AH - AL); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function step(a, b, hex) {
    var x1 = X(a[0]), y1 = Y(a[1]), x2 = X(b[0]), y2 = Y(b[1]), n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 1) return "";
    var u = (x2 - x1) / n, w = (y2 - y1) / n, r = Math.min(8, n), look = 'style="stroke:color-mix(in srgb, ' + hex + ' 78%, var(--ink, #1a1a1a));stroke-width:2.4;fill:none"';
    return '<polyline ' + look + ' points="' + [[x1, y1], [x2, y2], [x2 - r * u + 0.5 * r * w, y2 - r * w - 0.5 * r * u], [x2, y2],
      [x2 - r * u - 0.5 * r * w, y2 - r * w + 0.5 * r * u]].map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = C0 + v.gas + v.lime, a = A0 + 2 * v.lime, p = pH(c, a), y = carbonate(c, p);
      return { c: c, a: a, pH: p, carbonate: y, omega: OM * y,
        say: v.gas === 0 && v.lime === 0 ? "today" : p < P0 ? (y < Y00 ? "down" : "apart") : (y > Y00 ? "up" : "apart") };
    },
    draw: function (v, m, t) {
      var out = [], i, c, a, pts, h;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [1900, 1950, 2000, 2050, 2100, 2150].forEach(function (x) {
        out.push('<line class="grid" x1="' + t.f2(X(x)) + '" y1="' + Y0 + '" x2="' + t.f2(X(x)) + '" y2="' + Y1 + '"/>');
        out.push(text("num", X(x), Y0 + 14, x));
      });
      [2200, 2250, 2300, 2350, 2400].forEach(function (y) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(y)) + '" x2="' + X1 + '" y2="' + t.f2(Y(y)) + '"/>');
        out.push(text("num", X0 - 5, Y(y) + 3.5, y, "end"));
      });
      for (i = 77; i <= 84; i++) {
        for (pts = [], h = Math.pow(10, -i / 10), c = CL; c <= CH; c += 2) { a = alk(c, h); if (a >= AL && a <= AH) pts.push([X(c), Y(a)]); }
        if (pts.length < 12) continue;
        out.push('<line class="alt" x1="' + t.f2(pts[0][0]) + '" y1="' + t.f2(pts[0][1]) + '" x2="' + t.f2(pts[pts.length - 1][0]) + '" y2="' + t.f2(pts[pts.length - 1][1]) + '"/>');
        out.push(text("num", pts[pts.length - 1][0] + (pts[pts.length - 1][0] > X1 - 3 ? 5 : 0), pts[pts.length - 1][1] - 3, t.num(i / 10, 1), pts[pts.length - 1][0] > X1 - 3 ? "start" : "middle"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      out.push(text("lab", X1 + 6, Y0 + 32, '<tspan class="it">C</tspan><tspan font-size="7" dy="3">T</tspan><tspan dx="3" dy="-3">(µmol/kg)</tspan>', "end"));
      out.push(text("lab", 4, Y1 - 10, '<tspan class="it">A</tspan><tspan font-size="7" dy="3">T</tspan><tspan dx="3" dy="-3">(µmol/kg)</tspan>', "start"));
      out.push(step([C0, A0], [C0 + v.gas, A0], "#1D4ED8"));
      out.push(step([C0 + v.gas, A0], [m.c, m.a], "#B45309"));
      out.push('<circle class="dot-a" r="3.4" cx="' + t.f2(X(C0)) + '" cy="' + t.f2(Y(A0)) + '"/>');
      return out.join("");
    }
  };
})());
