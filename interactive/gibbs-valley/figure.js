/* P2, chapter 5: the valley of the Gibbs energy for N2O4 and NO2, with a ball that you put on it. */
chbFigure("gibbs-valley", (function () {
  var W = 400, H = 230, X0 = 46, X1 = 384, Y0 = 194, Y1 = 34, R = 8.314462618e-3, T0 = 298.15;

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function xlnx(n, all) { return n > 0 ? n * Math.log(n / all) : 0; }
  function standard(T) { return 4.73 * T / T0 + 57.2 * (1 - T / T0); }
  function energy(v, a) {                              // from pure N2O4 at the same pressure
    var T = v.t + 273.15, all = 1 + a;
    return standard(T) * a + R * T * (xlnx(1 - a, all) + xlnx(2 * a, all) + a * Math.log(v.p));
  }
  function X(a) { return X0 + (X1 - X0) * a; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = v.t + 273.15, a = v.part / 100, g = standard(T), k = Math.exp(-g / (R * T));
      var q = 4 * a * a * v.p / (1 - a * a), low = 100 * Math.sqrt(k / (k + 4 * v.p));
      return { k: k, dg: g + R * T * Math.log(q), low: low, say: Math.abs(low - v.part) <= 0.5 ? "rest" : low > v.part ? "right" : "left" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], lo = 0, hi = 0, i, e, a = v.part / 100, vi = t.lang === "vi";
      for (i = 0; i <= 200; i++) { e = energy(v, i / 200); pts.push(e); lo = Math.min(lo, e); hi = Math.max(hi, e); }
      var room = Math.max(hi - lo, 1), step = room > 24 ? 10 : room > 12 ? 5 : room > 5 ? 2 : 1, k;
      lo -= 0.08 * room; hi += 0.05 * room;
      function Y(g) { return Y0 - (Y0 - Y1) * (g - lo) / (hi - lo); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = Math.ceil(lo / step); k * step <= hi; k++) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + t.f2(Y(k * step)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k * step)) + '"/>',
          text("num", X0 - 7, Y(k * step) + 3.5, t.num(k * step, 0), "end"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y1 + '" x2="' + X0 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      [0, 20, 40, 60, 80, 100].forEach(function (s) {
        out.push('<line class="tick" x1="' + X(s / 100) + '" y1="' + Y0 + '" x2="' + X(s / 100) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(s / 100), Y0 + 16, s));
      });
      out.push(text("lab", X1, Y0 + 31, vi ? "phần bị tách, %" : "part split, %", "end"));
      out.push(text("lab", X0 - 4, 18, vi ? "<tspan font-style=\"italic\">G</tspan> so với lúc đầu, kJ" : "<tspan font-style=\"italic\">G</tspan> from the start, kJ", "start"));
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(Y(pts[0])) + '" x2="' + X1 + '" y2="' + t.f2(Y(pts[200])) + '"/>');
      out.push('<polyline class="path" fill="none" points="' + pts.map(function (g, j) { return t.f2(X(j / 200)) + "," + t.f2(Y(g)); }).join(" ") + '"/>');
      e = energy(v, m.low / 100);
      out.push('<line class="tick" x1="' + t.f2(X(m.low / 100)) + '" y1="' + t.f2(Y(e)) + '" x2="' + t.f2(X(m.low / 100)) + '" y2="' + Y0 + '"/>');
      out.push('<circle class="fill-a" cx="' + t.f2(X(a)) + '" cy="' + t.f2(Y(energy(v, a)) - 6) + '" r="6"/>');
      return out.join("");
    },
  };
})());
