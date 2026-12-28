/* Q1, chapter 14: H2 is pulled from 1 to 10 bohr; one determinant, two configurations, all configurations; see figure.yaml. */
chbFigure("pull-h2-again", (function () {
  var W = 460, H = 230, EV = 27.211386246, RED = "#DC2626", BROWN = "#B45309", GREEN = "#15803D";
  var X = [1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.5, 5.0, 5.5, 6.0, 7.0, 8.0, 9.0, 10.0];
  var Y = [
    [-1.083847, -1.124225, -1.133027, -1.125838, -1.110505, -1.091206, -1.064925, -1.038431, -1.012938, -0.989018, -0.9669, -0.946632, -0.928168, -0.911414, -0.882564, -0.859082, -0.840006, -0.824501, -0.801544, -0.786035, -0.775286, -0.767606],
    [-1.097283, -1.139985, -1.151473, -1.147402, -1.135682, -1.120512, -1.100177, -1.080583, -1.062992, -1.047962, -1.035628, -1.025862, -1.018378, -1.012806, -1.005888, -1.002497, -1.000916, -1.000202, -0.999747, -0.999661, -0.999646, -0.999643],
    [-1.121675, -1.162773, -1.172633, -1.16692, -1.153554, -1.13674, -1.114363, -1.092756, -1.073217, -1.056347, -1.04233, -1.031083, -1.022349, -1.015767, -1.007471, -1.003327, -1.001357, -1.000443, -0.999829, -0.999694, -0.999661, -0.999651],
    [0.00606, 0.00856, 0.012, 0.01666, 0.02287, 0.03098, 0.04442, 0.06226, 0.08508, 0.113, 0.14548, 0.18128, 0.21865, 0.25573, 0.32301, 0.37625, 0.41519, 0.44252, 0.47405, 0.48846, 0.49493, 0.49781]];
  /* A smooth curve (natural cubic spline) through the computed points. */
  function bend(y) {
    var n = X.length, m = [], c = [], d = [], i, a, b, p;
    for (i = 0; i < n; i++) { m.push(0); c.push(0); d.push(0); }
    for (i = 1; i < n - 1; i++) {
      a = X[i] - X[i - 1]; b = X[i + 1] - X[i]; p = 2 * (a + b) - a * c[i - 1];
      c[i] = b / p; d[i] = (6 * ((y[i + 1] - y[i]) / b - (y[i] - y[i - 1]) / a) - a * d[i - 1]) / p;
    }
    for (i = n - 2; i > 0; i--) m[i] = d[i] - c[i] * m[i + 1];
    return m;
  }
  var M = Y.map(bend);
  function at(k, r) {
    var i = 0, h, a, b, y = Y[k], m = M[k];
    while (i < X.length - 2 && r > X[i + 1]) i++;
    h = X[i + 1] - X[i]; a = (X[i + 1] - r) / h; b = (r - X[i]) / h;
    return a * y[i] + b * y[i + 1] + ((a * a * a - a) * m[i] + (b * b * b - b) * m[i + 1]) * h * h / 6;
  }
  function px(r) { return 46 + (r - 1) * 27; }
  function py(e) { return 30 + (-0.75 - e) * 340; }
  function line(k, col, dash) {
    var out = "", i, r;
    for (i = 0; i <= 90; i++) { r = 1 + i / 10; out += (i ? "L" : "M") + px(r).toFixed(1) + " " + py(at(k, r)).toFixed(1); }
    return '<path d="' + out + '" fill="none" stroke="' + col + '" stroke-width="2"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + "/>";
  }
  function text(c, x, y, t, side) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + t + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = at(0, v.R), two = at(1, v.R), all = at(2, v.R), w = Math.min(0.5, Math.max(0, at(3, v.R)));
      return { one: one, two: two, all: all, gap: (one - all) * EV, left: (two - all) * EV, share: 100 * w,
        say: v.R < 1.95 ? "dodge" : v.R < 5.95 ? "between" : "decide" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, e, r, x;
      for (i = 0; i < 5; i++) {
        e = -1.2 + i / 10;
        out += '<line class="grid" x1="46" x2="289" y1="' + py(e).toFixed(1) + '" y2="' + py(e).toFixed(1) + '"/>' + text("num", 42, py(e) + 4, e.toFixed(1).replace("-", "\u2212").replace(".", vi ? "," : "."), "end");
      }
      for (r = 2; r <= 10; r += 2) out += text("num", px(r), 199, String(r));
      out += '<line class="axis" x1="46" x2="289" y1="183" y2="183"/><line class="axis" x1="46" x2="46" y1="30" y2="183"/>';
      out += '<line class="axis" stroke-dasharray="2 3" x1="' + px(v.R).toFixed(1) + '" x2="' + px(v.R).toFixed(1) + '" y1="30" y2="183"/>';
      out += line(0, RED, "6 3") + line(1, BROWN, "7 2 2 2") + line(2, GREEN, "");
      [[m.one, RED], [m.two, BROWN], [m.all, GREEN]].forEach(function (q) { out += '<circle cx="' + px(v.R).toFixed(1) + '" cy="' + py(q[0]).toFixed(1) + '" r="4" fill="' + q[1] + '"/>'; });
      out += text("num", 46, 18, vi ? "năng lượng, hartree" : "energy, hartree", "start") + text("num", 167, 218, vi ? "khoảng cách, bohr" : "distance, bohr");
      out += text("num", 375, 18, vi ? "phần góp của hai cấu hình" : "shares of the two");
      [100 - m.share, m.share].forEach(function (s, k) {
        x = 325 + 60 * k;
        out += '<rect x="' + x + '" y="' + (183 - 1.3 * s).toFixed(1) + '" width="40" height="' + (1.3 * s).toFixed(1) + '" fill="' + BROWN + '" fill-opacity="' + (k ? 0.75 : 0.45) + '"/>';
        out += text("num", x + 20, 177 - 1.3 * s, s.toFixed(0) + " %") + text("num", x + 20, 199, k ? (vi ? "thứ hai" : "second") : (vi ? "thứ nhất" : "first"));
      });
      return out + '<line class="axis" x1="315" x2="435" y1="183" y2="183"/>';
    },
  };
})());
