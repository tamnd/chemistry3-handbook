/* F5, chapter 8: the program that chooses its steps, for A, B and C to 400,000 s. The reader turns the tolerance. The still twin is figs/F5/f5-08-choose.py. */
chbFigure("turn-the-tolerance", (function () {
  var W = 460, H = 290, X0 = 62, X1 = 440, Y0 = 34, Y1 = 236, STOPS = [0.4, 4, 40, 400, 4e3, 4e4, 4e5], RIGHT = 0.715827069, kept = {};
  function solve(m, s) {
    var a = [m[0].concat(s[0]), m[1].concat(s[1]), m[2].concat(s[2])], i, j, k, top, f, x = [0, 0, 0];
    for (k = 0; k < 3; k++) {
      top = k;
      for (i = k + 1; i < 3; i++) if (Math.abs(a[i][k]) > Math.abs(a[top][k])) top = i;
      f = a[k]; a[k] = a[top]; a[top] = f;
      for (i = k + 1; i < 3; i++) { f = a[i][k] / a[k][k]; for (j = k; j < 4; j++) a[i][j] -= f * a[k][j]; }
    }
    for (i = 2; i >= 0; i--) { x[i] = a[i][3]; for (j = i + 1; j < 3; j++) x[i] -= a[i][j] * x[j]; x[i] /= a[i][i]; }
    return x;
  }
  /* One step of h seconds with the slope at its end. */
  function end(y, h) {
    var x = y.slice(), n, i, r, s, d, done;
    for (n = 0; n < 60; n++) {
      r = [0.04 * x[0], 3e7 * x[1] * x[1], 1e4 * x[1] * x[2]];
      s = [y[0] + h * (r[2] - r[0]) - x[0], y[1] + h * (r[0] - r[1] - r[2]) - x[1], y[2] + h * r[1] - x[2]];
      d = solve([[1 + 0.04 * h, -h * 1e4 * x[2], -h * 1e4 * x[1]], [-0.04 * h, 1 + h * (6e7 * x[1] + 1e4 * x[2]), h * 1e4 * x[1]], [0, -h * 6e7 * x[1], 1]], s);
      for (done = true, i = 0; i < 3; i++) { x[i] += d[i]; done = done && Math.abs(d[i]) <= 1e-12 * Math.abs(x[i]) + 1e-25; }
      if (done) break;
    }
    return x;
  }
  function run(p) {
    if (kept[p]) return kept[p];
    var share = Math.pow(10, -p), c = [1, 0, 0], t = 0, h = 1e-9 * STOPS[0], dots = [], refused = 0, at40 = 0, q, i, g, one, two, miss, next;
    for (q = 0; q < STOPS.length; q++) {
      while (t < STOPS[q] * (1 - 1e-12)) {
        g = Math.min(h, STOPS[q] - t);
        one = end(c, g);
        two = end(end(c, g / 2), g / 2);
        for (miss = 1e-6, i = 0; i < 3; i++) miss = Math.max(miss, Math.abs(two[i] - one[i]) / (share * Math.abs(two[i]) + share * 1e-6));
        next = g * Math.min(5, Math.max(0.2, 0.9 / Math.sqrt(miss)));
        if (miss <= 1) {
          c = [0, 1, 2].map(function (k) { return two[k] + (two[k] - one[k]); });
          t += g; dots.push([t, g, g === h]);
          h = g === h ? next : Math.max(h, next);
        } else { refused++; h = next; }
      }
      if (q === 2) at40 = c[0];
    }
    return (kept[p] = { dots: dots, refused: refused, at40: at40 });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v.p), miss = +(1e6 * Math.abs(r.at40 - RIGHT)).toFixed(6);
      return { steps: r.dots.length, refused: r.refused, a: r.at40, miss: miss, say: miss > 500 ? "rough" : miss > 20 ? "figure" : "fine" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, y, r = run(v.p), up = ["\u207b\u2079", "\u207b\u2076", "\u207b\u00b3", "", "\u00b3"], keep = Math.ceil(r.dots.length / 400);
      function px(s) { return X0 + (X1 - X0) * (Math.log10(s) + 9) / 14.602; }
      function py(s) { return Y1 - (Y1 - Y0) * (Math.log10(s) + 10) / 15; }
      function text(a, b, s, at) { return '<text x="' + a + '" y="' + b + '" font-size="13" text-anchor="' + (at || "start") + '" fill="currentColor">' + s + "</text>"; }
      out += '<path d="M' + X0 + " " + (Y0 - 10) + "V" + Y1 + "H" + (X1 + 8) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>';
      for (i = 0; i < 5; i++) {
        x = px(Math.pow(10, 3 * i - 9)); y = py(Math.pow(10, 3 * i - 9));
        out += '<path d="M' + x.toFixed(1) + " " + Y1 + "v5M" + X0 + " " + y.toFixed(1) + 'h-5" stroke="currentColor"/>' + text(x.toFixed(1), Y1 + 19, i === 3 ? "1" : "10" + up[i], "middle") + text(X0 - 8, (y + 4).toFixed(1), i === 3 ? "1" : "10" + up[i], "end");
      }
      /* A step that was cut short because an answer was wanted there gets no dot. */
      for (i = 0; i < r.dots.length; i += keep) if (r.dots[i][2] && r.dots[i][0] > 1e-9) out += '<circle cx="' + px(r.dots[i][0]).toFixed(1) + '" cy="' + py(r.dots[i][1]).toFixed(1) + '" r="2.6" style="fill:color-mix(in srgb, #1D4ED8 78%, var(--ink, #1a1a1a))"/>';
      return out + text(X0 + 8, 18, vi ? "độ dài của bước, s" : "length of the step in s") + text((X0 + X1) / 2, 276, vi ? "thời gian, s" : "time in s", "middle");
    },
  };
})());
