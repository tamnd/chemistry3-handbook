/* Q2, chapter 10: six computed lines of formaldehyde and the curve for a width that you choose; see figure.yaml. */
chbFigure("lines-to-curve", (function () {
  var W = 460, H = 300, X0 = 16, X1 = 446, FOOT = 246, TOP = 44, BLUE = "#1D4ED8", LEFT = 3200, RIGHT = 1000;
  var L = [[1197.7, 1.4], [1277.7, 12.8], [1561.7, 6.4], [1851.6, 99.3], [2917.0, 56.3], [2968.2, 165.3]];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function curve(x, w) {
    var y = 0;
    L.forEach(function (l) { var d = (x - l[0]) / (w / 2); y += 100 / Math.LN10 * 2 * l[1] / (Math.PI * w) / (1 + d * d); });
    return y;
  }
  function tops(w) {
    var n = 0, x, a = curve(1000, w), b = curve(1001, w), c;
    for (x = 1002; x <= 3300; x++) { c = curve(x, w); if (b > a && b >= c) n++; a = b; b = c; }
    return n;
  }
  function X(v) { return X0 + (X1 - X0) * (LEFT - v) / (LEFT - RIGHT); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = tops(v.width);
      return { tops: n, high: curve(1851.6, v.width), say: n < 6 ? "melted" : v.width <= 20 ? "sharp" : "touching" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", x, best = 0, w = v.width;
      for (x = RIGHT; x <= LEFT; x += 1) best = Math.max(best, curve(x, w));
      function Y(e) { return FOOT - (FOOT - TOP) * e / best; }
      [3000, 2500, 2000, 1500].forEach(function (g) { out += '<line class="grid" x1="' + t.f2(X(g)) + '" x2="' + t.f2(X(g)) + '" y1="' + TOP + '" y2="' + FOOT + '"/>'; });
      L.forEach(function (l) { out += '<line x1="' + t.f2(X(l[0])) + '" x2="' + t.f2(X(l[0])) + '" y1="' + FOOT + '" y2="' + t.f2(FOOT - Math.max(3, 0.8 * (FOOT - TOP) * l[1] / 165.3)) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>'; });
      for (x = LEFT; x >= RIGHT; x -= 2) d += (x < LEFT ? "L" : "M") + t.f2(X(x)) + " " + t.f2(Y(curve(x, w)));
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(BLUE) + ';stroke-width:2.2"/>';
      out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      [3000, 2500, 2000, 1500, 1000].forEach(function (g) { out += '<line class="axis" x1="' + t.f2(X(g)) + '" x2="' + t.f2(X(g)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(g) - (g === 1000 ? 6 : 0), FOOT + 17, g); });
      out += text("lab", (X0 + X1) / 2, FOOT + 40, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹");
      return out + text("lab", X0, 20, vi ? "vạch: từ tệp" : "lines: from the file", "start") + text("lab", X1, 20, vi ? "đường cong: độ rộng do bạn chọn" : "curve: the width is your choice", "end", BLUE);
    }
  };
})());
