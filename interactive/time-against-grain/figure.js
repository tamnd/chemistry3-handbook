/* M2, chapter 12: the time that a layer needs to become as thick as a grain, on paper with powers of ten. t = a^2 / 2D, a model.
   The still twin is figs/M2/m2-12-time-against-grain.py. */
chbFigure("time-against-grain", (function () {
  var W = 440, H = 330, X = 58, Y = 270, YEAR = 365.25 * 86400;
  var MARKS = [[1, "a second", "một giây"], [60, "a minute", "một phút"], [3600, "an hour", "một giờ"], [86400, "a day", "một ngày"], [YEAR, "a year", "một năm"], [1000 * YEAR, "1000 years", "1000 năm"]];
  var SIZES = ["10 nm", "", "1 \u00b5m", "", "100 \u00b5m", "", "1 cm"];
  function px(a) { return X + 282 * (a + 8) / 6; }
  function py(b) { return Y - 236 * (b + 5) / 19; }
  function power(a, d) { return 2 * a - d - Math.log(2) / Math.LN10; }
  function mix(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + '%, var(--paper, #ffffff))"'; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function feel(b, vi, num) {
    var s = Math.pow(10, b), u = [[YEAR, "years", "năm"], [86400, "days", "ngày"], [3600, "hours", "giờ"], [60, "minutes", "phút"], [1, "seconds", "giây"], [1e-3, "ms", "ms"], [0, "\u00b5s", "\u00b5s"]], k = 0, n;
    while (s < u[k][0]) k += 1;
    n = s / (u[k][0] || 1e-6);
    if (n >= 99999.5) { var e = Math.floor(Math.log(n) / Math.LN10 + 1e-9); return num(n / Math.pow(10, e), 1) + " \u00d7 10<tspan font-size=\"75%\" dy=\"-5\">" + e + "</tspan><tspan dy=\"5\"> " + u[k][vi ? 2 : 1] + "</tspan>"; }
    if (n >= 100) n = Number(n.toPrecision(2));
    return num(n, n < 9.95 ? 1 : 0) + " " + u[k][vi ? 2 : 1];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = power(v.a, v.d);
      return { grain: Math.pow(10, v.a) * 1e6, power: b, say: b < Math.log(60) / Math.LN10 ? "quick" : b < Math.log(YEAR) / Math.LN10 ? "wait" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y;
      function word(p, q, s, side) { return '<text class="lab" x="' + p.toFixed(1) + '" y="' + q.toFixed(1) + '" text-anchor="' + (side || "start") + '">' + s + "</text>"; }
      function seg(x0, y0, x1, y1, more) { return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" ' + more + "/>"; }
      for (k = -5; k <= 14; k += 5) out += seg(X, py(k), px(-2), py(k), 'stroke="#9CA3AF" stroke-width="' + (k === -5 ? 1 : 0.4) + '"') + word(X - 6, py(k) + 4, k === 0 ? "1" : '10<tspan font-size="75%" dy="-5">' + (k < 0 ? "\u2212" : "") + Math.abs(k) + "</tspan>", "end");
      for (k = 0; k < 7; k++) out += seg(px(k - 8), Y, px(k - 8), Y + 5, 'stroke="#9CA3AF" stroke-width="1"') + (SIZES[k] ? word(px(k - 8), Y + 19, SIZES[k], "middle") : "");
      MARKS.forEach(function (q) { var h = py(Math.log(q[0]) / Math.LN10); out += seg(X, h, px(-2), h, ink("stroke", "#B45309") + ' stroke-width="0.7" stroke-dasharray="4 4"') + word(px(-2) + 6, h + 4, q[vi ? 2 : 1]); });
      out += word(X, 18, vi ? "thời gian, s" : "time in s") + word(px(-2), Y + 42, vi ? "bề rộng của hạt" : "size of the grain", "end");
      if (v.d !== -15) out += seg(px(-8), py(power(-8, -15)), px(-2), py(power(-2, -15)), 'stroke="#9CA3AF" stroke-width="1.6" stroke-dasharray="6 5"');
      out += seg(px(-8), py(power(-8, v.d)), px(-2), py(power(-2, v.d)), ink("stroke", "#0F6868") + ' stroke-width="2.6"');
      x = px(v.a); y = py(m.power);
      out += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" ' + ink("fill", "#BE123C") + "/>";
      return out + word(X + 10, 50, (vi ? "điểm đỏ: " : "red point: ") + feel(m.power, vi, t.num));
    },
  };
})());
