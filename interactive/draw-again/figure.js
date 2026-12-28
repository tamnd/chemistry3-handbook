/* Q2, chapter 12: lists drawn again from 74 errors, and the range of their mean absolute errors. See figure.yaml.
   The still twin is figs/Q2/q2-12-draw-again.py. */
chbFigure("draw-again", (function () {
  var W = 440, H = 250, X0 = 24, X1 = 424, BASE = 200;
  var D = [1.8828, 2.6359, 2.092, 2.0502, 1.5481, 1.5481, 1.046, 0.8786, 0.3766, 0.7113, 4.3932, 4.2258, 4.1422, 3.5564, 4.435,
    4.3932, 4.6024, 4.6024, 4.1003, 3.933, 0.3766, 0.4602, 0.7531, 0.0837, 0.7113, 0.5858, -0.251, 6.7362, 6.7362, 6.3597,
    5.481, 6.2342, 6.1505, 6.3597, 6.0668, 6.527, 5.8576, 6.1923, 5.3974, 5.8576, 5.5229, 4.979, 1.2134, 1.4644, 1.5062,
    1.1297, 0.4184, 0.9205, 0.5021, -0.2929, 1.1715, -0.9623, -0.2092, -5.23, -5.481, -5.1045, -2.9288, -3.389, -2.9288, -3.2217,
    -0.2092, 0.1674, -3.0125, -2.2594, -0.0418, -0.2929, -3.0125, -3.7238, -1.9665, -3.8911, -2.5941, -3.389, -2.9288, -4.184];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, paint, more) {
    return "<line " + paint + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (more || "") + "/>";
  }
  function X(v) { return X0 + (X1 - X0) * (v - 2) / 2; }
  // all 1000 lists, drawn once
  var all = null;
  function lists() {
    if (all) return all;
    all = [];
    for (var state = 2014, i, k, s; all.length < 1000;) {
      for (k = 0, s = 0; k < D.length; k++) { state = state * 16807 % 2147483647; i = state % D.length; s += Math.abs(D[i]); }
      all.push(s / D.length);
    }
    return all;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = lists().slice(0, v.n), s = a.slice().sort(function (x, y) { return x - y; });
      return { last: a[v.n - 1], low: s[Math.ceil(v.n / 40) - 1], high: s[Math.ceil(39 * v.n / 40) - 1], say: v.n === 1 ? "one" : v.n < 200 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], heap = [], top = 10, k;
      for (k = 0; k < 40; k++) heap.push(0);
      lists().slice(0, v.n).forEach(function (e) { var b = Math.floor((e - 2) / 0.05); heap[b]++; top = Math.max(top, heap[b]); });
      heap.forEach(function (n, i) {
        if (n) out.push("<rect " + ink("fill", "#1D4ED8") + ' fill-opacity="0.45" x="' + (X0 + 10 * i) + '" y="' + (BASE - 150 * n / top).toFixed(1) + '" width="9.4" height="' + (150 * n / top).toFixed(1) + '"/>');
      });
      out.push(line(X0, BASE, X1, BASE, 'stroke="currentColor"', ""));
      [2, 2.5, 3, 3.5, 4].forEach(function (e) { out.push(line(X(e), BASE, X(e), BASE + 5, 'stroke="currentColor"', ""), text(X(e), BASE + 18, t.num(e, 1))); });
      out.push(line(X(m.low), BASE - 6, X(m.high), BASE - 6, 'stroke="currentColor"', ' stroke-width="5"'));
      out.push("<circle " + ink("fill", "#BE123C") + ' cx="' + X(m.last).toFixed(1) + '" cy="30" r="5"/>');
      out.push(text(X(m.last) + (m.last < 3 ? 10 : -10), 34, vi ? "danh sách mới nhất" : "newest list", m.last < 3 ? "start" : "end"));
      out.push(text(W / 2, H - 8, vi ? "sai số tuyệt đối trung bình của một danh sách, kJ/mol" : "mean absolute error of one list, kJ/mol"));
      return out.join("");
    },
  };
})());
