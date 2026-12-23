/* A1, chapter 11: the readings of a blank and of a glass with a little dye, as two hills of one width, and a line between
   "nothing" and "dye". One width is 0.0012 in the signal and 0.024 mg/L. The still picture is
   figs/A1/a1-11-where-to-draw-the-line.py. */
chbFigure("where-to-draw-the-line", (function () {
  var W = 420, H = 250, X0 = 16, X1 = 404, Y0 = 200, Y1 = 24;

  function hill(z) { return Math.exp(-z * z / 2); }
  function over(z) {                                          // the part of a hill beyond z widths, by Simpson's rule
    var n = 400, h = z / n, sum = hill(0) + hill(z), k;
    for (k = 1; k < n; k++) sum += (k % 2 ? 4 : 2) * hill(k * h);
    return 0.5 - sum * h / 3 / Math.sqrt(2 * Math.PI);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = v.c / 0.024, alarm = 100 * over(v.z), miss = v.c === 0 ? 0 : 100 * (1 - over(v.z - m));   // an empty glass has nothing to miss
      return { alarm: alarm, miss: miss, limit: 0.024 * v.z, say: v.c === 0 ? "empty" : Math.abs(v.z - m) < 0.05 ? "coin" : alarm > 5 ? "low" : miss > 5 ? "high" : "good" };
    },
    draw: function (v, m, t) {
      var mid = v.c / 0.024, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function X(z) { return X0 + (X1 - X0) * (z + 3.6) / 13; }
      function Y(a) { return Y0 - (Y0 - Y1) * a / 1.1; }
      function part(c, a, b, colour, deep) {
        var d = "M" + t.f2(X(a)) + " " + Y0, i, z;
        if (b <= a) return;
        for (i = 0; i <= 50; i++) { z = a + (b - a) * i / 50; d += "L" + t.f2(X(z)) + " " + t.f2(Y(hill(z - c))); }
        out.push('<path fill="' + colour + '" fill-opacity="' + deep + '" d="' + d + "L" + t.f2(X(b)) + " " + Y0 + 'Z"/>');
      }
      function edge(c, colour) {
        var d = "", i, z;
        for (i = 0; i <= 80; i++) { z = Math.max(-3.6, c - 4) + (c + 4 - Math.max(-3.6, c - 4)) * i / 80; d += (i ? "L" : "M") + t.f2(X(Math.min(z, 9.4))) + " " + t.f2(Y(hill(Math.min(z, 9.4) - c))); }
        out.push('<path fill="none" stroke="' + colour + '" stroke-width="2.2" d="' + d + '"/>');
      }
      for (k = -3; k <= 9; k += 3) out.push('<text class="num" x="' + t.f2(X(k)) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + (k < 0 ? "\u2212" + -k : k) + "</text>");
      part(0, -3.6, v.z, "#6B7280", 0.2);
      if (v.c > 0) {
        part(mid, v.z, Math.min(9.4, mid + 4), "#1D4ED8", 0.2);
        part(mid, Math.max(-3.6, mid - 4), v.z, "#B91C1C", 0.4);
      }
      part(0, v.z, Math.max(4, v.z), "#B91C1C", 0.9);
      edge(0, "#6B7280");
      if (v.c > 0) edge(mid, "#1D4ED8");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>');
      out.push('<line x1="' + t.f2(X(v.z)) + '" x2="' + t.f2(X(v.z)) + '" y1="' + Y0 + '" y2="8" stroke="#B45309" stroke-width="2.6"/>');
      return out.join("");
    },
  };
})());
