/* S2, chapter 5: the spout of a kettle, the clear gap, the white cloud, and the air after it. The places are those of
   figs/S2/s2-05-spout-large.py and the shapes those of figs/S2/_s2_steam.py. 40 units for a centimetre. */
chbFigure("way-of-the-steam", (function () {
  var H = 304.8, SAY = ["steam", "cloud", "air"], RED = "#B3261E", INK = "#23262E";
  var BODY = [[-1.25, 0.06], [-1.34, 0.6], [-1.05, 1.35], [-0.5, 1.72], [0.5, 1.72], [1.05, 1.35], [1.34, 0.6], [1.25, 0.06], [0, 0]];
  var SPOUT = [[0.95, 1.2], [1.4, 1.36], [1.6, 1.74], [1.7, 2.06], [2.06, 1.92], [1.96, 1.5], [1.72, 0.86], [1.1, 0.42]];
  var LID = [[-0.6, 1.66], [-0.4, 1.95], [0, 2.03], [0.4, 1.95], [0.6, 1.66], [0, 1.6]];
  var ARCH = [[-0.8, 1.4], [-0.92, 2.3], [-0.5, 2.82], [0, 2.94], [0.5, 2.82], [0.92, 2.3], [0.8, 1.4]];
  var CLOUD = [[0, 0, 0.3], [0.42, 0.34, 0.42], [0.5, -0.1, 0.32], [0.98, 0.52, 0.52], [1.02, -0.02, 0.38], [1.55, 0.3, 0.5], [1.6, 0.82, 0.38], [2.1, 0.56, 0.4], [2.48, 0.88, 0.24]];
  var RINGS = [[6.12, 4.72, 0.72], [8.65, 5.5, 1.5], [12.1, 6.2, 0.8]];

  function curve(points, closed) {                           // a soft curve through points of the kettle
    var p = points.map(function (q) { return [40 * (2.35 + 1.55 * q[0]), H - 40 * (1.0 + 1.55 * q[1])]; }), n = p.length;
    function at(i) { return closed ? p[(i + n) % n] : p[Math.max(0, Math.min(n - 1, i))]; }
    var d = "M" + p[0][0].toFixed(1) + " " + p[0][1].toFixed(1);
    for (var i = 0; i < (closed ? n : n - 1); i += 1) {
      var a = at(i - 1), b = at(i), c = at(i + 1), e = at(i + 2);
      d += "C" + [b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, c[0], c[1]].map(function (v) { return v.toFixed(1); }).join(" ");
    }
    return d + (closed ? "Z" : "");
  }

  function path(d, fill, line, width) {
    return '<path d="' + d + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + width + '"/>';
  }

  function circle(x, y, r, fill, line, width) {              // in centimetres of the still picture
    return '<circle cx="' + (40 * x).toFixed(1) + '" cy="' + (H - 40 * y).toFixed(1) + '" r="' + (40 * r).toFixed(1) + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + width + '"/>';
  }

  function scene() {
    var s = '<rect x="2" y="2" width="534" height="300" rx="12" fill="#FFF6E3" stroke="#C9B99C" stroke-width="2"/>';
    s += '<path d="M2 251H536V290Q536 302 524 302H14Q2 302 2 290Z" fill="#E9BE8A" stroke="#9A6A3A" stroke-width="2"/>';
    s += path(curve(ARCH, false), "none", "#7A4B22", 16) + path(curve(ARCH, false), "none", "#DDAE74", 12);
    s += path(curve(SPOUT, true), "#BFC8D2", "#46505C", 2.6) + path(curve(BODY, true), "#BFC8D2", "#46505C", 2.6) + path(curve(LID, true), "#D5DCE3", "#46505C", 2.2);
    s += circle(2.35, 1.0 + 1.55 * 2.12, 0.2, "#DDAE74", "#7A4B22", 2.2);
    [["#FFFFFF", "#8D97A3", 4], ["#FFFFFF", "none", 0]].forEach(function (v) {
      CLOUD.forEach(function (q) { s += circle(7.15 + 1.18 * q[0], 5.0 + 1.18 * q[1], 1.18 * q[2], v[0], v[1], v[2]); });
    });
    return s;
  }

  return {
    view: "0 0 538 305",
    model: function (v) {
      var n = Math.round(v.place);
      return { rings: n, say: SAY[n - 1] };
    },
    draw: function (v) {
      var n = Math.round(v.place), s = scene(), k, q, here;
      for (k = 1; k <= n; k += 1) {
        q = RINGS[k - 1];
        here = k === n;
        s += circle(q[0], q[1], q[2], "none", "#FFFFFF", here ? 11 : 7) + circle(q[0], q[1], q[2], "none", here ? RED : "#8A5A56", here ? 7 : 3);
        s += '<text x="' + (40 * q[0]).toFixed(1) + '" y="' + (H - 40 * (q[1] - q[2]) + 28).toFixed(1) + '" text-anchor="middle" font-size="24" font-weight="700" fill="' + INK + '">' + k + "</text>";
      }
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
