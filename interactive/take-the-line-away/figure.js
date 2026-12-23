/* A1, chapter 11: the forty points of the load cell of Pontius (data/A1/pontius/extract/points.csv), and a line or a curve
   that is taken away from them part by part. The scale follows the tallest point. The still picture is
   figs/A1/a1-11-take-the-line-away.py. */
chbFigure("take-the-line-away", (function () {
  var W = 420, H = 262, X0 = 64, X1 = 404, Y0 = 212, Y1 = 22;
  var D = [.11019, .21956, .32949, .43899, .54803, .65694, .76562, .87487, .98292, 1.09146, 1.20001, 1.30822, 1.41599, 1.52399, 1.63194, 1.73947, 1.84646, 1.95392, 2.06128, 2.16844,
    .11052, .22018, .32939, .43886, .54798, .65739, .76596, .87474, .98300, 1.09150, 1.20004, 1.30818, 1.41613, 1.52408, 1.63159, 1.73965, 1.84696, 1.95445, 2.06177, 2.16829];
  var LINE = [0.006149684210526347, 0.722102581453634, 0], CURVE = [0.0006735657894740527, 0.7320591604010025, -0.0031608187134501827];

  function load(k) { return 0.15 * (k % 20 + 1); }
  function f(q, x) { return q[0] + q[1] * x + q[2] * x * x; }
  function left(v) {
    var q = v.curve ? CURVE : LINE, out = [], k;
    for (k = 0; k < 40; k++) out.push(D[k] - v.part / 100 * f(q, load(k)));
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = left(v), big = 0, k;
      for (k = 0; k < 40; k++) big = Math.max(big, Math.abs(z[k]));
      return { big: 1000 * big, taller: 2.16844 / big, say: v.part < 100 ? (v.part < 90 ? "line" : "nearly") : v.curve ? "cloud" : "arch" };
    },
    draw: function (v, m, t) {
      var z = left(v), top = m.big / 1000 * 1.15, low = v.part < 100 ? 1.15 * Math.min(0, Math.min.apply(null, z)) : -top, q = v.curve ? CURVE : LINE, out, k, d = "", x, mark;
      out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(a) { return X0 + (X1 - X0) * a / 3.15; }
      function Y(a) { return Y0 - (Y0 - Y1) * (a - low) / (top - low); }
      mark = Math.pow(10, Math.floor(Math.log(top) / Math.LN10));
      if (top / mark >= 5) mark *= 2; else if (top / mark < 2) mark /= 2;
      for (k = Math.ceil(low / mark - 1e-9); k * mark <= top; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(k * mark)) + '" y2="' + t.f2(Y(k * mark)) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(Y(k * mark) + 4) + '" text-anchor="end">' + (k ? t.num(k * mark, mark < 0.001 ? 4 : mark < 0.01 ? 3 : mark < 0.1 ? 2 : 1) : "0") + "</text>");
      for (k = 0; k <= 3; k++) out.push('<line class="grid" x1="' + t.f2(X(k)) + '" x2="' + t.f2(X(k)) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + t.f2(X(k)) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= 60; k++) { x = 3.15 * k / 60; d += (k ? "L" : "M") + t.f2(X(x)) + " " + t.f2(Y((1 - v.part / 100) * f(q, x))); }
      out.push('<path fill="none" class="ref" d="' + d + '"/>');
      for (k = 0; k < 40; k++) out.push('<circle cx="' + t.f2(X(load(k))) + '" cy="' + t.f2(Y(z[k])) + '" r="3.4" fill="#1D4ED8"/>');
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      return out.join("");
    },
  };
})());
