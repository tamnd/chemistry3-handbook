/* B1, chapter 11: a ball of radius 1 micrometre fills through its sheet, against time in powers of ten. The still picture is figs/B1/b1-11-filling-a-ball.py. */
chbFigure("filling-a-ball", (function () {
  var W = 440, H = 300, INK = "#1a1a1a", GRID = "#D5D9DE", CURVE = "#1D4ED8", HOUR = "#BE123C", MARK = "#6B7280";
  var FOUR = [["water", "nước", 3.4e-3], ["glycerol", "glycerol", 5.4e-6], ["glucose", "glucose", 3.0e-11], ["Na⁺", "Na⁺", 1.6e-13]];
  function tau(p) { return 1e-4 / (3 * p); }                                   /* r is 1 µm, that is 1e-4 cm */
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = tau(Math.pow(10, Math.round(v.power))), share = 100 * (1 - Math.exp(-3600 / s));
      return { tau: s, share: share, say: share > 99 ? "full" : share < 1 ? "empty" : "part" };
    },
    draw: function (v, m, t) {
      var f = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d = "", s;
      function X(sec) { return 52 + 21 * (Math.log(sec) / Math.LN10 + 4); }     /* from 1e-4 to 1e9 seconds */
      function Y(p) { return 214 - 1.36 * p; }
      function line(x1, y1, x2, y2, c, w, more) { out += '<line x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '" stroke="' + c + '" stroke-width="' + w + '"' + (more || "") + "/>"; }
      function text(x, y, z, anchor, c) { out += '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' + (c ? ' style="fill:' + c + '"' : "") + ">" + z + "</text>"; }
      [0, 50, 100].forEach(function (p) { line(X(1e-4), Y(p), X(1e9), Y(p), GRID, 0.8); text(X(1e-4) - 6, Y(p) + 5, String(p), "end"); });
      text(8, 60, vi ? "% bên trong so với bên ngoài" : "inside, % of outside", "start");
      [["1 s", 1], [vi ? "1 phút" : "1 min", 60], [vi ? "1 ngày" : "1 day", 86400], [vi ? "1 năm" : "1 year", 3.156e7]].forEach(function (r, j) {
        line(X(r[1]), Y(0), X(r[1]), Y(0) + 6, INK, 1.2); text(X(r[1]) + (j === 0 ? -8 : j === 1 ? 6 : 0), Y(0) + 21, r[0]);
      });
      for (k = -4; k <= 9; k++) line(X(Math.pow(10, k)), Y(0), X(Math.pow(10, k)), Y(0) + 3, INK, 0.9);
      line(X(1e-4), Y(0), X(1e9), Y(0), INK, 1.3); line(X(1e-4), Y(0), X(1e-4), Y(100), INK, 1.3);
      line(X(3600), Y(0), X(3600), Y(100) - 12, HOUR, 1.5, ' stroke-dasharray="5 4"');
      text(X(3600), Y(100) - 17, vi ? "1 giờ" : "1 hour", "middle", HOUR);
      for (k = 0; k <= 130; k++) { s = Math.pow(10, -4 + k / 10); d += (k ? "L" : "M") + f(X(s)) + " " + f(Y(100 * (1 - Math.exp(-s / m.tau)))); }
      out += '<path d="' + d + '" fill="none" stroke="' + CURVE + '" stroke-width="2.6"/>';
      line(X(m.tau), Y(63.2), X(m.tau), Y(0), CURVE, 1, ' stroke-dasharray="2 3"');
      out += '<circle cx="' + f(X(m.tau)) + '" cy="' + f(Y(63.2)) + '" r="4.5" fill="' + CURVE + '"/>';
      /* where tau lies for four substances */
      FOUR.forEach(function (r) {
        var x = X(tau(r[2]));
        out += '<path d="M' + f(x) + ' 246l-5 9h10z" fill="' + MARK + '"/>'; text(x, 270, r[vi ? 1 : 0], "middle", MARK);
      });
      text(X(1e-4), 291, vi ? "τ của bốn chất" : "τ of four substances", "start", MARK);
      /* the ball after one hour */
      var g = m.share / 100, a = 26;
      out += '<circle cx="388" cy="100" r="' + a + '" fill="' + CURVE + '" fill-opacity="' + f(0.75 * g) + '" stroke="' + INK + '" stroke-width="1.6"/>';
      text(388, 146, vi ? "sau 1 giờ" : "after 1 hour");
      return out;
    },
  };
})());
