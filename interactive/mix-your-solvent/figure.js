/* O3, chapter 11: the line of tert-butyl chloride against Y, and a second substance with a slope m. The still picture is
   figs/O3/o3-11-winstein-line.py. */
chbFigure("mix-your-solvent", (function () {
  var W = 420, H = 300, X0 = 48, X1 = 404, Y0 = 236, Y1 = 44, K80 = 9.24e-6;
  var K = [[0, 9.7e-8], [10, 1.73e-6], [20, 9.24e-6], [30, 4.07e-5], [40, 1.27e-4], [50, 3.67e-4], [60, 1.29e-3], [100, 3.3e-2]];
  function lg(x) { return Math.log(x) / Math.LN10; }
  function power(w) {
    if (w === 20) return 0;
    for (var i = 1; w > K[i][0]; i++) ;
    var a = K[i - 1], b = K[i];
    return lg(a[1]) + (lg(b[1]) - lg(a[1])) * (w - a[0]) / (b[0] - a[0]) - lg(K80);
  }
  // The half-life in a unit that a clock on the wall would use.
  function clock(s, t) {
    var u = s > 129600 ? [86400, "days", "ngày"] : s > 5400 ? [3600, "hours", "giờ"] : s > 90 ? [60, "minutes", "phút"] : [1, "seconds", "giây"], x = s / u[0];
    return t.num(x, x < 10 ? 1 : 0) + " " + (t.lang === "vi" ? u[2] : u[1]);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = power(v.water);
      return { y: y, judge: Math.pow(10, y), second: Math.pow(10, v.m * y), say: v.water === 20 ? "start" : v.water < 20 ? "less" : v.water > 60 && v.water < 100 ? "gap" : "more" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      function X(y) { return t.f2(X0 + (X1 - X0) * (y + 2.5) / 6.5); }
      function Y(l) { return t.f2(Y0 - (Y0 - Y1) * (l + 8) / 7); }
      function dot(x, y, ink, r, full) { out.push('<circle cx="' + X(x) + '" cy="' + Y(y) + '" r="' + r + '" fill="' + (full ? ink : "#FFFFFF") + '" stroke="' + ink + '" stroke-width="1.8"/>'); }
      for (k = -2; k <= 4; k++) out.push('<line class="grid" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + (k < 0 ? "−" + -k : k) + "</text>");
      for (k = -8; k <= -2; k += 2) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(+Y(k) + 4) + '" text-anchor="end">−' + -k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      var l0 = lg(K80);
      out.push('<line x1="' + X(m.y) + '" x2="' + X(m.y) + '" y1="' + Y1 + '" y2="' + Y0 + '" stroke="#6B7280" stroke-width="1.2" stroke-dasharray="2 3"/>');
      out.push('<line x1="' + X(-2.4) + '" y1="' + Y(l0 - 2.4) + '" x2="' + X(3.8) + '" y2="' + Y(l0 + 3.8) + '" stroke="#0F6868" stroke-width="2.2"/>');
      out.push('<line x1="' + X(-2.4) + '" y1="' + Y(l0 - 2.4 * v.m) + '" x2="' + X(3.8) + '" y2="' + Y(l0 + 3.8 * v.m) + '" stroke="#86198F" stroke-width="2.2" stroke-dasharray="7 4"/>');
      K.forEach(function (a) { dot(lg(a[1]) - l0, lg(a[1]), "#0F6868", 2.6, true); });
      dot(m.y, l0 + v.m * m.y, "#86198F", 5.5, false);
      dot(m.y, l0 + m.y, "#0F6868", 5.5, true);
      out.push('<text class="lab" x="' + (X0 - 40) + '" y="16">lg <tspan font-style="italic">k</tspan></text>');
      out.push('<text class="lab" x="' + X1 + '" y="16" text-anchor="end"><tspan font-style="italic">tert</tspan>-butyl chloride: ' + (vi ? "một nửa sau " : "half after ") + clock(Math.LN2 / (K80 * m.judge), t) + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 42) + '" text-anchor="end">' + (vi ? "khả năng ion hoá " : "ionising power ") + '<tspan font-style="italic">Y</tspan></text>');
      return out.join("");
    },
  };
})());
