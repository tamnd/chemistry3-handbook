/* P3, chapter 5: the area under C/T of benzoic acid from 0 K to a temperature that the reader slides, and the entropy that it gives. See figure.yaml. */
chbFigure("p3-area-from-cold", (function () {
  var ENTROPY = "#86198F";
  /* T in K, C and S in J/(mol K), from the table of 1951 */
  var DATA = [[0.0, 0.0, 0.0], [2.0, 0.0155, 0.0052], [4.0, 0.1242, 0.0414], [6.0, 0.4191, 0.1397], [8.0, 0.9924, 0.3313], [10.0, 1.923, 0.6454],
    [12.0, 3.242, 1.107], [14.0, 4.932, 1.729], [16.0, 6.824, 2.509], [18.0, 8.854, 3.429], [20.0, 11.0, 4.473], [22.0, 13.17, 5.623],
    [24.0, 15.46, 6.867], [26.0, 17.61, 8.189], [28.0, 19.78, 9.574], [30.0, 21.92, 11.012], [32.0, 24.03, 12.494], [34.0, 26.08, 14.012],
    [36.0, 28.05, 15.56], [38.0, 29.91, 17.126], [40.0, 31.68, 18.706], [42.0, 33.36, 20.293], [44.0, 34.98, 21.882], [46.0, 36.55, 23.472],
    [48.0, 38.06, 25.06], [50.0, 39.5, 26.643], [55.0, 42.81, 30.565], [60.0, 45.88, 34.424], [65.0, 48.65, 38.207], [70.0, 51.24, 41.908],
    [75.0, 53.52, 45.522], [80.0, 55.85, 49.05], [85.0, 58.13, 52.505], [90.0, 60.14, 55.886], [95.0, 62.04, 59.189], [100.0, 63.93, 62.419],
    [105.0, 65.82, 65.584], [110.0, 67.69, 68.689], [115.0, 69.6, 71.74], [120.0, 71.51, 74.742], [125.0, 73.38, 77.7], [130.0, 75.27, 80.614],
    [135.0, 77.18, 83.491], [140.0, 79.09, 86.332], [145.0, 80.99, 89.141], [150.0, 82.9, 91.919], [155.0, 84.81, 94.668], [160.0, 86.75, 97.391],
    [165.0, 88.72, 100.09], [170.0, 90.7, 102.77], [175.0, 92.69, 105.43], [180.0, 94.7, 108.07], [185.0, 96.72, 110.69], [190.0, 98.75, 113.29],
    [195.0, 100.8, 115.89], [200.0, 102.89, 118.46], [205.0, 104.99, 121.03], [210.0, 107.11, 123.59], [215.0, 109.25, 126.13], [220.0, 111.4, 128.67],
    [225.0, 113.58, 131.2], [230.0, 115.78, 133.72], [235.0, 117.99, 136.23], [240.0, 120.22, 138.74], [245.0, 122.46, 141.24], [250.0, 124.71, 143.74],
    [255.0, 126.97, 146.23], [260.0, 129.24, 148.71], [265.0, 131.52, 151.2], [270.0, 133.81, 153.68], [273.16, 135.26, 155.24], [275.0, 136.1, 156.15],
    [280.0, 138.4, 158.63], [285.0, 140.71, 161.1], [290.0, 143.03, 163.56], [295.0, 145.35, 166.03], [298.16, 146.81, 167.59], [300.0, 147.66, 168.49],
    [305.0, 149.98, 170.95], [310.0, 152.3, 173.41], [315.0, 154.63, 175.86], [320.0, 156.96, 178.32], [325.0, 159.28, 180.77], [330.0, 161.6, 183.22],
    [335.0, 163.91, 185.67], [340.0, 166.22, 188.11], [345.0, 168.53, 190.56], [350.0, 170.84, 193.0], [355.0, 173.17, 195.44], [360.0, 175.52, 197.88],
    [365.0, 177.9, 200.31], [370.0, 180.34, 202.75], [375.0, 182.81, 205.19], [380.0, 185.25, 207.62], [385.0, 187.64, 210.06], [390.0, 190.05, 212.5],
    [395.0, 192.47, 214.93], [395.522, 192.74, 215.19]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  /* the two lines of a table round T, and the cubic curve between them with the slopes C/T at both ends */
  function pair(rows, T) { for (var i = 1; i < rows.length - 1 && T > rows[i][0];) i += 1; return [rows[i - 1], rows[i]]; }
  function ratio(r) { return r[0] ? r[1] / r[0] : 0; }
  function entropy(rows, T) {
    var p = pair(rows, T), a = p[0], b = p[1], w = b[0] - a[0], x = (T - a[0]) / w, y = 1 - x;
    return (1 + 2 * x) * y * y * a[2] + x * y * y * w * ratio(a) + x * x * (3 - 2 * x) * b[2] - x * x * y * w * ratio(b);
  }
  function f1(x) { return x.toFixed(1); }
  /* a frame with its curves: box in pixels, ranges, ticks */
  function frame(g, xt, yt) {
    var out = "";
    yt.forEach(function (k) {
      out += (k ? '<line class="grid" x1="' + g.l + '" y1="' + f1(g.y(k)) + '" x2="' + g.r + '" y2="' + f1(g.y(k)) + '"/>' : "") +
        '<text class="num" x="' + (g.l - 5) + '" y="' + f1(g.y(k) + 4) + '" text-anchor="end">' + k + "</text>";
    });
    xt.forEach(function (k) {
      out += '<line class="axis" x1="' + f1(g.x(k)) + '" y1="' + g.b + '" x2="' + f1(g.x(k)) + '" y2="' + (g.b + 4) + '"/><text class="num" x="' + f1(g.x(k)) + '" y="' + (g.b + 16) +
        '" text-anchor="middle">' + k + "</text>";
    });
    return out + '<line class="axis" x1="' + g.l + '" y1="' + g.b + '" x2="' + g.r + '" y2="' + g.b + '"/><line class="axis" x1="' + g.l + '" y1="' + g.b + '" x2="' + g.l + '" y2="' + g.t + '"/>';
  }
  function box(l, r, t, b, xm, ym) {
    return { l: l, r: r, t: t, b: b, x: function (v) { return l + (r - l) * v / xm; }, y: function (v) { return b - (b - t) * v / ym; } };
  }
  function way(g, pts) { return pts.map(function (p) { return f1(g.x(p[0])) + "," + f1(g.y(p[1])); }).join(" "); }
  function line(g, pts, hex, more) { return '<polyline points="' + way(g, pts) + '" fill="none" stroke-width="2.2" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function dot(g, p, hex, hollow) {
    return '<circle cx="' + f1(g.x(p[0])) + '" cy="' + f1(g.y(p[1])) + '" r="' + (hollow ? 3 : 5) + '" stroke-width="1.4" style="' + (hollow ? "fill:var(--paper, #ffffff);" + ink("stroke", hex) : ink("fill", hex)) + '"/>';
  }
  var LEFT = box(38, 226, 26, 214, 400, 0.9), RIGHT = box(276, 464, 26, 214, 400, 225);
  function cp(T) { var p = pair(DATA, T), x = (T - p[0][0]) / (p[1][0] - p[0][0]); return p[0][1] + x * (p[1][1] - p[0][1]); }
  function over(T) { var p = pair(DATA, T), x = (T - p[0][0]) / (p[1][0] - p[0][0]); return ratio(p[0]) + x * (ratio(p[1]) - ratio(p[0])); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 476 250",
    model: function (v) {
      return { s: entropy(DATA, v.T), c: cp(v.T), ratio: over(v.T), say: v.T < 13 ? "cold" : v.T < 100 ? "steep" : v.T < 299.5 ? "flat" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", area = [[0, 0]], s = [], k;
      for (k = 0; k <= 120; k++) area.push([v.T * k / 120, over(v.T * k / 120)]);
      area.push([v.T, 0]);
      for (k = 0; k <= 100; k++) s.push([3.95 * k, entropy(DATA, 3.95 * k)]);
      return decimals('<rect class="bg" x="0" y="0" width="476" height="250"/>' + frame(LEFT, [0, 100, 200, 300, 400], [0, 0.2, 0.4, 0.6, 0.8]) + frame(RIGHT, [0, 100, 200, 300, 400], [0, 50, 100, 150, 200]) +
        '<polygon points="' + way(LEFT, area) + '" fill="' + ENTROPY + '" fill-opacity="0.35"/>' + line(LEFT, DATA.map(function (r) { return [r[0], ratio(r)]; }), ENTROPY) +
        line(RIGHT, s, ENTROPY) + line(RIGHT, [[v.T, 0], [v.T, m.s], [0, m.s]], "#475569", 'stroke-dasharray="4 4"') + dot(LEFT, [v.T, m.ratio], ENTROPY) + dot(RIGHT, [v.T, m.s], ENTROPY) +
        '<text class="num" x="8" y="13">C/T, J/(mol K²)</text><text class="num" x="246" y="13">S, J/(mol K)</text>' +
        [132, 370].map(function (x) { return '<text class="num" x="' + x + '" y="246" text-anchor="middle">' + (vi ? "nhiệt độ, K" : "temperature in K") + "</text>"; }).join(""), t);
    }
  };
})());
