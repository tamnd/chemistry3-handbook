/* T4, chapter 1: a learning curve on paper with equal factors. See figure.yaml. */
chbFigure("learn-by-doubling", (function () {
  var W = 460, H = 290, BLUE = "#40566F", GREEN = "#0F766E", GREY = "#6B7280", X0 = 50, X1 = 330, Y0 = 226, Y1 = 36, MOST = 12;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, name) { return '<line class="' + (name || "axis") + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(n) { return X0 + Math.log(n) / Math.log(2) / MOST * (X1 - X0); }
  function Y(c) { return Y1 + (2 - Math.log(c) / Math.LN10) / 2 * (Y0 - Y1); }
  function cost(n, r) { return 100 * Math.pow(n, Math.log(r / 100) / Math.LN2); }
  function bar(x, c, hex) { return '<rect x="' + x + '" y="' + (Y0 - 1.6 * c).toFixed(1) + '" width="34" height="' + (1.6 * c).toFixed(1) + '" fill-opacity="0.7" ' + ink("fill", hex) + "/>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.pow(2, v.doublings), c = cost(n, v.ratio);
      return { units: n, cost: c, times: 100 / c, say: v.ratio === 100 ? "none" : v.doublings === 0 ? "first" : c > 50 ? "slow" : c > 10 ? "half" : "tenth" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, pts = [];
      [1, 10, 100, 1000].forEach(function (n) { out += line(X(n), Y0, X(n), Y0 + 4) + text(X(n), Y0 + 18, String(n)); });
      [1, 2, 5, 10, 20, 50, 100].forEach(function (c) { out += line(X0 - 4, Y(c), X0, Y(c)) + text(X0 - 8, Y(c) + 4, String(c), "end"); });
      out += line(X0, Y0, X1 + 8, Y0) + line(X0, Y0, X0, Y1 - 8);
      out += text(8, 16, vi ? "giá của một đơn vị" : "cost of one unit", "start") + text((X0 + X1) / 2, Y0 + 40, vi ? "số đơn vị đã làm" : "units made so far");
      for (k = 0; k <= v.doublings; k++) out += '<circle cx="' + X(Math.pow(2, k)).toFixed(1) + '" cy="' + Y(cost(Math.pow(2, k), v.ratio)).toFixed(1) + '" r="3" ' + ink("fill", GREY) + "/>";
      for (k = 0; k <= MOST; k++) pts.push(X(Math.pow(2, k)).toFixed(1) + "," + Y(cost(Math.pow(2, k), v.ratio)).toFixed(1));
      out += '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2.4" ' + ink("stroke", BLUE) + "/>";
      out += '<circle cx="' + X(m.units).toFixed(1) + '" cy="' + Y(m.cost).toFixed(1) + '" r="6" ' + ink("fill", GREEN) + "/>";
      out += bar(362, 100, BLUE) + bar(410, m.cost, GREEN) + line(354, Y0, 452, Y0);
      out += text(379, Y0 - 166, "100") + text(427, Y0 - 1.6 * m.cost - 6, t.num(m.cost, 1));
      return out + text(379, Y0 + 18, vi ? "đầu" : "first", "middle", BLUE) + text(427, Y0 + 18, vi ? "nay" : "now", "middle", GREEN);
    },
  };
})());
