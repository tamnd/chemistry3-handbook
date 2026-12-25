/* T1, chapter 12: lost gas, pumping and their sum in dollars for 100 kmol of fresh gas; see figure.yaml. */
chbFigure("cos-purge", (function () {
  var W = 460, H = 262, X0 = 46, X1 = 440, Y0 = 214, Y1 = 34, TOP = 30, RED = "#B91C1C", BLUE = "#465B73", GREY = "#6B7280";
  function x(a) { return X0 + (X1 - X0) * a / 60; }
  function y(d) { return Y0 - (Y0 - Y1) * d / TOP; }
  function cost(q, v) { return { lost: v.gas * q, pump: v.pumping / 1000 * (391 - 5 * q + 396 / q) }; }
  function text(u, w, s, anchor, colour) {
    return '<text class="num" x="' + u.toFixed(1) + '" y="' + w.toFixed(1) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>";
  }
  function line(a, b, c, d, colour, width) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" fill="none" stroke="' + colour + '" stroke-width="' + width + '"/>';
  }
  function curve(f, colour, width) {
    var d = "";
    for (var a = 3; a <= 60; a += 0.5) { var s = f(100 / a - 1); if (s <= TOP) d += (d ? "L" : "M") + x(a).toFixed(1) + " " + y(s).toFixed(1); }
    return '<path d="' + d + '" fill="none" stroke="' + colour + '" stroke-width="' + width + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.pumping / 1000 / v.gas, q = Math.sqrt(396 * r / (1 - 5 * r)), c = cost(q, v);
      return { best: 100 / (q + 1), lost: c.lost, pump: c.pump, sum: c.lost + c.pump, say: r <= 0.0085 ? "close" : r < 0.0118 ? "near" : "open" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 0; k <= 30; k += 10) out += line(X0, y(k), X1, y(k), "#D1D5DB", 1) + text(X0 - 7, y(k) + 4, k, "end");
      for (k = 0; k <= 60; k += 10) out += line(x(k), Y0, x(k), Y0 + 5, GREY, 1) + text(x(k), Y0 + 19, k, "middle");
      out += line(X0, Y0, X1, Y0, GREY, 1.4) + line(X0, Y0, X0, Y1 - 8, GREY, 1.4);
      out += text(16, 16, vi ? "đô la cho 100 kmol khí mới" : "dollars for 100 kmol of fresh gas", "start");
      out += text((X0 + X1) / 2, Y0 + 39, vi ? "argon trong dòng xả, phần trăm" : "argon in the purge, percent", "middle");
      out += curve(function (q) { return cost(q, v).lost; }, RED, 2) + curve(function (q) { return cost(q, v).pump; }, BLUE, 2);
      out += curve(function (q) { var c = cost(q, v); return c.lost + c.pump; }, "#1a1a1a", 2.8);
      out += line(x(m.best), Y0, x(m.best), y(m.sum), GREY, 1.2) + '<circle cx="' + x(m.best).toFixed(1) + '" cy="' + y(m.sum).toFixed(1) + '" r="5.5" fill="#1a1a1a"/>';
      out += text(x(m.best), y(m.sum) - 13, t.num(m.sum, 1), "middle");
      return out + text(X1, 16, vi ? "tổng" : "sum", "end") + text(X1 - (vi ? 44 : 38), 16, vi ? "tiền bơm" : "pumping", "end", BLUE) + text(X1 - (vi ? 112 : 104), 16, vi ? "tiền khí mất" : "lost gas", "end", RED);
    },
  };
})());
