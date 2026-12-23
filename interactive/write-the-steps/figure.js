/* F5, chapter 8: three steps of A, B and C that the reader switches on and off, the table of the changes, and the curves to 40 s. The still twin is figs/F5/f5-08-list.py. */
chbFigure("write-the-steps", (function () {
  var W = 460, H = 270, X0 = 262, X1 = 446, Y0 = 40, Y1 = 214, N = 240;
  var K = [0.04, 3e7, 1e4], NU = [[-1, 1, 0], [0, -1, 1], [1, -1, 0]], NAMES = ["A \u2192 B", "2 B \u2192 B + C", "B + C \u2192 A + C"];
  var HUE = ["#1D4ED8", "#B45309", "#0F6868"];
  /* One step with the slope at its end. Only b needs an equation: a and c follow from it. */
  function end(y, h, on) {
    var k1 = on[0] * K[0], k2 = on[1] * K[1], k3 = on[2] * K[2], x = y.slice(), n, i, r, s, m, d;
    for (n = 0; n < 60; n++) {
      r = [k1 * x[0], k2 * x[1] * x[1], k3 * x[1] * x[2]];
      s = [y[0] + h * (r[2] - r[0]) - x[0], y[1] + h * (r[0] - r[1] - r[2]) - x[1], y[2] + h * r[1] - x[2]];
      m = [[1 + h * k1, -h * k3 * x[2], -h * k3 * x[1]], [-h * k1, 1 + h * (2 * k2 * x[1] + k3 * x[2]), h * k3 * x[1]], [0, -2 * h * k2 * x[1], 1]];
      d = solve(m, s);
      for (i = 0; i < 3; i++) x[i] += d[i];
      if (Math.abs(d[0]) + Math.abs(d[1]) + Math.abs(d[2]) < 1e-15) break;
    }
    return x;
  }
  function det(m) { return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]); }
  function solve(m, s) {
    var D = det(m), out = [], i, j, q;
    for (i = 0; i < 3; i++) {
      q = [m[0].slice(), m[1].slice(), m[2].slice()];
      for (j = 0; j < 3; j++) q[j][i] = s[j];
      out.push(det(q) / D);
    }
    return out;
  }
  function run(on) {
    var y = [1, 0, 0], t = 0, rows = [[0, y]], k, u, one, two, i;
    for (k = 0; k <= N; k++) {
      u = 1e-6 * Math.pow(4e7, k / N);
      one = end(y, u - t, on);
      two = end(end(y, (u - t) / 2, on), (u - t) / 2, on);
      y = [0, 1, 2].map(function (q) { return 2 * two[q] - one[q]; });
      t = u;
      rows.push([t, y]);
    }
    return rows;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var on = [v.s1, v.s2, v.s3], y = run(on)[N + 1][1];
      return { a: y[0], b: y[1], c: y[2], say: !v.s1 ? "nothing" : !v.s2 ? "store" : v.s3 ? "all" : "oneway" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', on = [v.s1, v.s2, v.s3], rows = run(on), j, i, x, y, d;
      function ink(c) { return "color-mix(in srgb, " + c + " 76%, var(--ink, #1a1a1a))"; }
      function text(px, py, s, at, c, o) { return '<text x="' + px + '" y="' + py + '" font-size="13" text-anchor="' + (at || "start") + '" style="fill:' + (c ? ink(c) : "currentColor") + '"' + (o ? ' opacity="' + o + '"' : "") + ">" + s + "</text>"; }
      for (j = 0; j < 3; j++) {
        y = 34 + 26 * j;
        out += '<rect x="10" y="' + (y - 11) + '" width="13" height="13" fill="none" stroke="currentColor"/>';
        if (on[j]) out += '<path d="M12 ' + (y - 5) + "l4 5l8 -11" + '" fill="none" stroke-width="2.4" style="stroke:' + ink("#0F6868") + '"/>';
        out += text(34, y, (j + 1) + ":  " + NAMES[j], "start", "", on[j] ? "" : "0.45");
      }
      for (i = 0; i < 3; i++) out += text(76 + 50 * i, 132, "ABC"[i], "middle", HUE[i]);
      for (j = 0; j < 3; j++) {
        y = 158 + 26 * j;
        out += text(20, y, String(j + 1), "middle");
        for (i = 0; i < 3; i++) out += text(76 + 50 * i, y, !on[j] || !NU[j][i] ? "\u00b7" : NU[j][i] > 0 ? "+1" : "\u22121", "middle");
      }
      out += '<path d="M8 140H206M8 218H206" stroke="currentColor" stroke-width="1"/>';
      out += '<path d="M' + X0 + " " + (Y0 - 10) + "V" + Y1 + "H" + (X1 + 8) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>';
      for (i = 0; i <= 40; i += 10) { x = X0 + (X1 - X0) * i / 40; out += '<path d="M' + x + " " + Y1 + 'v5" stroke="currentColor"/>' + text(x, Y1 + 19, String(i), "middle"); }
      for (i = 0; i <= 1; i++) out += text(X0 - 9, Y1 - (Y1 - Y0) * i + 4, String(i), "end");
      for (i = 0; i < 3; i++) {
        for (d = "", j = 0; j < rows.length; j++) d += (j ? "L" : "M") + (X0 + (X1 - X0) * rows[j][0] / 40).toFixed(1) + " " + (Y1 - (Y1 - Y0) * rows[j][1][i]).toFixed(1);
        out += '<path d="' + d + '" fill="none" stroke-width="2.6"' + (i === 2 ? ' stroke-dasharray="7 4"' : "") + ' style="stroke:' + ink(HUE[i]) + '"/>';
        x = X1 - 8 - 16 * i;
        for (j = 0; j < N && rows[j][0] < 40 * (x - X0) / (X1 - X0); ) j++;
        y = Y1 - (Y1 - Y0) * rows[j][1][i] - 9;
        out += text(x, y.toFixed(1), "ABC"[i], "middle", HUE[i]);
      }
      return out + text(X0 + 8, 20, vi ? "phần của lượng ban đầu" : "share of the start") + text((X0 + X1) / 2, 256, vi ? "thời gian, s" : "time in s", "middle");
    },
  };
})());
