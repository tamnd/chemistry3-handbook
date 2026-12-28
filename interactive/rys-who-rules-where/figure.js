/* P10, Chapter 5: the attenuation of water and lead for each gram, and the shares of the three endings, at an energy that you choose. See figure.yaml. */
chbFigure("rys-who-rules-where", (function () {
  var Y0 = 246, Y1 = 46, W = 176, ALL = "#A16207", PART = "#15803D", PAIR = "#7C3AED", GREY = "#6B7280", MARK = "#B45309";
  /* keV, the whole, one electron takes all, one takes a part, a pair; 0 where nothing is drawn */
  var WATER = [[20, 0.8098, 0.5439, 0.1774, 0], [50, 0.2269, 0.0273, 0.1803, 0], [100, 0.1707, 0.0028, 0.1626, 0], [200, 0.137, 0.0003, 0.1353, 0], [500, 0.09687, 0, 0.09663, 0], [1000, 0.07072, 0, 0.07066, 0],
    [1461, 0.05833, 0, 0.05822, 0.000084], [2000, 0.04942, 0, 0.04901, 0.0004], [5000, 0.03031, 0, 0.02777, 0.0025], [10000, 0.02219, 0, 0.0171, 0.0051]];
  var LEAD = [[20, 86.37, 83.97, 0.069, 0], [50, 8.042, 7.292, 0.0948, 0], [88, 1.91, 1.55, 0.0985, 0], [88, 7.683, 7.32, 0.0985, 0], [100, 5.549, 5.237, 0.0989, 0], [200, 0.9986, 0.8464, 0.0897, 0], [300, 0.4032, 0.293, 0.0804, 0],
    [500, 0.1613, 0.0826, 0.0673, 0], [1000, 0.07102, 0.0181, 0.0499, 0], [1461, 0.05301, 0.0087, 0.0413, 0.0015], [2000, 0.04607, 0.005, 0.0348, 0.0055], [5000, 0.04272, 0.0013, 0.0198, 0.0215], [10000, 0.04972, 0.0005, 0.0122, 0.037]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function energy(k) { return 20 * Math.pow(500, k / 100); }
  /* the runs of points of one column; the step of lead at 88 keV begins a new run */
  function runs(rows, j) {
    var out = [], run = [];
    rows.forEach(function (r) {
      if (!r[j]) return;
      if (run.length && Math.log(r[0]) === run[run.length - 1][0]) { out.push(run); run = []; }
      run.push([Math.log(r[0]), Math.log(r[j])]);
    });
    out.push(run);
    return out;
  }
  /* a cubic curve through the points on two scales in steps of ten; 0 outside the points */
  function value(rows, j, e) {
    var x = Math.log(e), all = runs(rows, j), n, r, i, s, h, m0, m1, u;
    function d(k) { return (r[k + 1][1] - r[k][1]) / (r[k + 1][0] - r[k][0]); }
    function m(k) { return k === 0 ? d(0) : k === r.length - 1 ? d(k - 1) : (d(k - 1) + d(k)) / 2; }
    for (n = 0; n < all.length; n++) {
      r = all[n];
      for (i = 0; i < r.length - 1; i++) if (x >= r[i][0] - 1e-12 && x <= r[i + 1][0] + 1e-12) {
        h = r[i + 1][0] - r[i][0]; s = (x - r[i][0]) / h; m0 = m(i); m1 = m(i + 1); u = s * s;
        return Math.exp((2 * u * s - 3 * u + 1) * r[i][1] + (u * s - 2 * u + s) * h * m0 + (3 * u - 2 * u * s) * r[i + 1][1] + (u * s - u) * h * m1);
      }
    }
    return 0;
  }
  return {
    view: "0 0 476 330",
    model: function (v) {
      var e = energy(v.step), l = value(LEAD, 1, e), w = value(WATER, 1, e), a = value(LEAD, 2, e), p = value(LEAD, 3, e), q = value(LEAD, 4, e);
      return { energy: e, water: w, lead: l, ratio: l / w, say: q > p ? "pair" : p > a ? "part" : value(WATER, 2, e) > value(WATER, 3, e) ? "low" : "all" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="330"/>';
      function px(x0, e) { return x0 + W * Math.log(e / 20) / Math.log(500); }
      function py(y) { return Y0 - (Y0 - Y1) * (Math.log(y) / Math.LN10 + 3) / 5; }
      function graph(x0, rows, name) {
        var s = "", k, x = px(x0, m.energy), y;
        for (k = -3; k <= 2; k++) s += '<line x1="' + x0 + '" y1="' + f1(py(Math.pow(10, k))) + '" x2="' + (x0 + W) + '" y2="' + f1(py(Math.pow(10, k))) + '" stroke="' + GREY + '" stroke-opacity="0.35" stroke-width="1"/>' + text(x0 - 6, py(Math.pow(10, k)) + 4, t.num(Math.pow(10, k), Math.max(0, -k)), 'text-anchor="end"');
        for (k = 2; k <= 4; k++) s += '<line x1="' + f1(px(x0, Math.pow(10, k))) + '" y1="' + Y0 + '" x2="' + f1(px(x0, Math.pow(10, k))) + '" y2="' + Y1 + '" stroke="' + GREY + '" stroke-opacity="0.35" stroke-width="1"/>' + text(px(x0, Math.pow(10, k)) + (k === 4 ? 6 : 0), Y0 + 18, k === 4 ? (vi ? "10.000" : "10,000") : Math.pow(10, k), 'text-anchor="' + (k === 4 ? "end" : "middle") + '"');
        s += '<line x1="' + f1(x) + '" y1="' + Y0 + '" x2="' + f1(x) + '" y2="' + Y1 + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", MARK) + '"/>';
        [[1, null, 2.8], [2, ALL, 1.6], [3, PART, 1.6], [4, PAIR, 1.6]].forEach(function (c) {
          runs(rows, c[0]).forEach(function (r) {
            var i, z, u, pts = [], a = Math.exp(r[0][0]), b = Math.exp(r[r.length - 1][0]);
            for (i = 0; i <= 80; i++) { z = a * Math.pow(b / a, i / 80); if (a === 88 || Math.abs(a - 88) < 1e-9) z = Math.max(z, 88.0001); if (Math.abs(b - 88) < 1e-9) z = Math.min(z, 87.9999); u = value(rows, c[0], z); if (u >= 0.001) pts.push(f1(px(x0, z)) + "," + f1(py(u))); }
            s += '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="' + c[2] + '" ' + (c[1] ? 'style="' + ink("stroke", c[1]) + '"' : 'style="stroke:var(--ink, #1a1a1a)"') + "/>";
          });
        });
        if (rows === LEAD) s += '<line x1="' + f1(px(x0, 88)) + '" y1="' + f1(py(1.91)) + '" x2="' + f1(px(x0, 88)) + '" y2="' + f1(py(7.683)) + '" stroke-width="2.8" style="stroke:var(--ink, #1a1a1a)"/>';
        y = py(rows === LEAD ? m.lead : m.water);
        s += '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="5" style="' + ink("fill", MARK) + '"/>';
        return s + text(x0, 36, name) + text(x0 + W, Y0 + 38, vi ? "năng lượng, keV" : "energy, keV", 'text-anchor="end"');
      }
      out += graph(52, WATER, vi ? "nước" : "water") + graph(286, LEAD, vi ? "chì" : "lead") + text(8, 16, vi ? "cm² cho mỗi gam" : "cm² for each gram");
      [[8, null, vi ? "tổng" : "the whole", 2.8], [104, ALL, vi ? "một electron nhận hết" : "one takes all", 1.8], [254, PART, vi ? "nhận một phần" : "one takes a part", 1.8], [390, PAIR, vi ? "một cặp" : "a pair", 1.8]].forEach(function (c) {
        out += '<line x1="' + c[0] + '" y1="312" x2="' + (c[0] + 18) + '" y2="312" stroke-width="' + c[3] + '" ' + (c[1] ? 'style="' + ink("stroke", c[1]) + '"' : 'style="stroke:var(--ink, #1a1a1a)"') + "/>" + text(c[0] + 23, 316, c[2]);
      });
      return out;
    }
  };
})());
