/* S2, chapter 1: a puddle, the lines of chalk round it, and a clock. The edge is rim() of figs/S2/_s2.py; the water is k quarters as
   wide as at the first look. 40 units for a centimetre. */
chbFigure("ring-by-ring", (function () {
  var EDGE = [[-1.0, 0.02], [-0.78, 0.34], [-0.3, 0.42], [0.12, 0.36], [0.55, 0.45], [0.95, 0.2], [1.0, -0.1], [0.6, -0.36], [0.1, -0.33], [-0.4, -0.43], [-0.85, -0.28]];
  var SAY = ["one", "two", "three", "four", "five"], HOURS = [9, 11, 1, 3, 5];
  var CX = 190, CY = 165, R = 165;

  function rim(k) {                                          // a closed curve through the points
    var n = EDGE.length, p = EDGE.map(function (q) { return [CX + R * k * q[0], CY - 1.15 * R * k * q[1]]; });
    var d = "M" + p[0][0].toFixed(1) + " " + p[0][1].toFixed(1);
    for (var i = 0; i < n; i += 1) {
      var a = p[(i + n - 1) % n], b = p[i], c = p[(i + 1) % n], e = p[(i + 2) % n];
      d += "C" + [b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, c[0], c[1]].map(function (v) { return v.toFixed(1); }).join(" ");
    }
    return d + "Z";
  }

  function line(x0, y0, x1, y1, w) {
    return '<path d="M' + [x0, y0, x1, y1].map(function (v) { return v.toFixed(1); }).join(" ") + '" fill="none" stroke="#23262E" stroke-width="' + w + '"/>';
  }

  function clock(x, y, r, hour) {
    var s = '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="#FFFFFF" stroke="#23262E" stroke-width="3"/>';
    for (var k = 0; k < 12; k += 1) {
      var t = Math.PI * k / 6, q = k % 3 ? 0.82 : 0.7;
      s += line(x + q * r * Math.sin(t), y - q * r * Math.cos(t), x + 0.9 * r * Math.sin(t), y - 0.9 * r * Math.cos(t), k % 3 ? 1.5 : 3);
    }
    var h = Math.PI * hour / 6;
    return s + line(x, y, x + 0.46 * r * Math.sin(h), y - 0.46 * r * Math.cos(h), 6) + line(x, y, x, y - 0.7 * r, 3.5);
  }

  return {
    view: "0 0 540 346",
    model: function (v) {
      var n = Math.round(v.look);
      return { lines: Math.min(n, 4), size: 5 - n, hour: HOURS[n - 1], say: SAY[n - 1] };
    },
    draw: function (v) {
      var n = Math.round(v.look), k, s = '<rect x="4" y="4" width="372" height="338" rx="12" fill="#E6D3AB" stroke="#C2A46E" stroke-width="2"/>';
      if (n < 5) s += '<path d="' + rim((5 - n) / 4) + '" fill="#A9DBF2" stroke="#4C93B5" stroke-width="2"/>';
      for (k = 1; k <= Math.min(n, 4); k += 1) {
        var q = (5 - k) / 4;
        s += '<path d="' + rim(q) + '" fill="none" stroke="#A98A56" stroke-width="7"/><path d="' + rim(q) + '" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>';
        s += '<text x="' + (CX + R * q - 21).toFixed(1) + '" y="' + (CY + 8) + '" text-anchor="middle" font-size="20" font-weight="700" fill="#23262E">' + k + "</text>";
      }
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + clock(460, 165, 66, HOURS[n - 1]) + "</g>";
    },
  };
})());
