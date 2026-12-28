/* E4, chapter 7: fourteen samples of Murthy and Compston 1964 and twenty lines that chance has drawn from the doubt of the slope and of the
   start, as in figs/E4/e4-07-lines.py, where the still twin is. Each pair is the slope and the start of one line. */
chbFigure("many-lines-fit", (function () {
  var W = 430, H = 280, X0 = 50, X1 = 300, Y0 = 236, Y1 = 26, A0 = 372;
  var L = Math.LN2 / 49.7, BLUE = "#1D4ED8", RED = "#BE123C";
  var LINES = [[0.05493, 0.70611], [0.06868, 0.69643], [0.07004, 0.69804], [0.06665, 0.69992], [0.06238, 0.70167], [0.06483, 0.70156], [0.06984, 0.69681], [0.0647, 0.70182], [0.06645, 0.6991], [0.06056, 0.70197], [0.06387, 0.70065], [0.07092, 0.69704], [0.06968, 0.69935], [0.06835, 0.69865], [0.06087, 0.70235], [0.06484, 0.69856], [0.06557, 0.69877], [0.05807, 0.70464], [0.0653, 0.70039], [0.06278, 0.70195]];
  var STONES = [[0.787, 0.7478], [0.686, 0.74], [0.478, 0.7267], [0.656, 0.7471], [0.72, 0.7488], [0.709, 0.7467], [0.65, 0.7444], [0.608, 0.7435], [0.633, 0.7436], [0.671, 0.7435], [0.473, 0.73], [0.2154, 0.7129], [0.2135, 0.7146], [0.274, 0.7185]];
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function ring(x, y, r, hex) { return '<circle class="bg" cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" stroke-width="1.8" ' + ink("stroke", hex) + "/>"; }
  function px(x) { return X0 + (X1 - X0) * x / 0.9; }
  function py(y) { return Y0 + (Y1 - Y0) * (y - 0.69) / 0.07; }
  function pa(a) { return Y0 + (Y1 - Y0) * (a - 3.6) / 1.8; }
  function age(k) { return Math.log(1 + LINES[k][0]) / L; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = LINES.slice(0, v.n).map(function (q, k) { return age(k); });
      return { age: age(v.n - 1), low: Math.min.apply(null, all), high: Math.max.apply(null, all), start: LINES[v.n - 1][1], say: v.n < 3 ? "few" : v.n < 20 ? "some" : "all" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], k, q;
      [0.69, 0.71, 0.73, 0.75].forEach(function (y) { out.push(line(X0, py(y), X1, py(y), "#9CA3AF", 0.4), text("num", X0 - 6, py(y) + 4, t.num(y, 2), "end")); });
      out.push(line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1), line(X0, Y0, X1, Y0, "#1a1a1a", 1));
      [0, 0.2, 0.4, 0.6, 0.8].forEach(function (x) { out.push(line(px(x), Y0, px(x), Y0 + 4, "#1a1a1a", 1), text("num", px(x), Y0 + 17, t.num(x, 1))); });
      out.push(text("lab", X0 + 4, 13, "⁸⁷Sr/⁸⁶Sr", "start"), text("lab", (X0 + X1) / 2, Y0 + 35, "⁸⁷Rb/⁸⁶Sr"));
      for (k = 0; k < v.n; k++) {
        q = LINES[k];
        out.push(line(px(0), py(q[1]), px(0.86), py(q[1] + 0.86 * q[0]), k === v.n - 1 ? RED : BLUE, k === v.n - 1 ? 2.2 : 0.6));
      }
      STONES.forEach(function (p) { out.push(dot(px(p[0]), py(p[1]), 3, "#1a1a1a")); });
      out.push(text("lab", A0 + 8, 13, vi ? "tuổi, Ga" : "age, Ga"), line(A0, Y0, A0, Y1 - 6, "#1a1a1a", 1));
      [3.6, 4, 4.4, 4.8, 5.2].forEach(function (a) { out.push(line(A0 - 4, pa(a), A0, pa(a), "#1a1a1a", 1), text("num", A0 - 8, pa(a) + 4, t.num(a, 1), "end")); });
      for (k = 0; k < v.n; k++) out.push(ring(A0 + 10 + 9 * (k % 5), pa(age(k)), 3.6, k === v.n - 1 ? RED : BLUE));
      return out.join("");
    },
  };
})());
