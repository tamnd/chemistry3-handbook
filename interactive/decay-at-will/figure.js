/* S13, chapter 12: a sample that decays by chance, as steps beside the smooth line, and its first 200 atoms as dots. */
chbFigure("decay-at-will", (function () {
  var W = 430, H = 262, X0 = 44, X1 = 412, Y0 = 150, Y1 = 26, END = 20;
  var STEP = "#B3471B", memo = {};

  // mulberry32, a small generator of chance with a start number
  function dice(seed) {
    return function () {
      seed = (seed + 0x6D2B79F5) | 0;
      var x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
      return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
    };
  }
  // the times of decay of 2000 atoms, in half-lives
  function ends(run) {
    if (!memo[run]) {
      var d = dice(run), out = [], i;
      for (i = 0; i < 2000; i++) out.push(-Math.log2(1 - d()));
      memo[run] = out;
    }
    return memo[run];
  }
  function mix(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = v.t / v.half, left = ends(v.run).slice(0, v.n).filter(function (e) { return e > u; }).length, rule = v.n * Math.pow(0.5, u);
      return { left: left, rule: rule, gap: 100 * Math.abs(left - rule) / v.n, say: v.t === 0 ? "start" : v.n <= 100 ? "few" : v.n < 1000 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i, x, y, k;
      [0, 0.5, 1].forEach(function (q) {
        if (q) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(q) + '" x2="' + X1 + '" y2="' + Y(q) + '"/>');
        out.push(text("num", X0 - 6, Y(q) + 3.5, q * v.n, "end"));
      });
      [0, 5, 10, 15, 20].forEach(function (s) {
        if (s) out.push('<line class="grid" x1="' + X(s) + '" y1="' + Y0 + '" x2="' + X(s) + '" y2="' + Y1 + '"/>');
        out.push(text("num", X(s), Y0 + 13, s));
      });
      out.push('<path class="axis" d="M' + X0 + " " + (Y1 - 6) + "V" + Y0 + "H" + (X1 + 6) + '"/>');
      out.push(text("lab", X0 - 4, 13, vi ? "số nguyên tử còn lại" : "atoms left", "start"), text("lab", X1 + 6, Y0 + 27, vi ? "thời gian (min)" : "time (min)", "end"));
      for (i = 0; i <= 100; i++) pts.push(t.f2(X(i / 5)) + "," + t.f2(Y(Math.pow(0.5, i / 5 / v.half))));
      out.push('<polyline class="alt" points="' + pts.join(" ") + '"/>');
      // the steps up to the chosen time
      var gone = ends(v.run).slice(0, v.n).map(function (e) { return e * v.half; }).filter(function (e) { return e <= v.t; }).sort(function (a, b) { return a - b; });
      pts = [t.f2(X(0)) + "," + t.f2(Y(1))];
      gone.forEach(function (e, j) {
        pts.push(t.f2(X(e)) + "," + t.f2(Y(1 - j / v.n)), t.f2(X(e)) + "," + t.f2(Y(1 - (j + 1) / v.n)));
      });
      pts.push(t.f2(X(v.t)) + "," + t.f2(Y(m.left / v.n)));
      out.push('<polyline fill="none" stroke-width="1.8" stroke="' + STEP + '" style="stroke:' + mix(STEP) + '" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot" r="3.4" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(m.left / v.n)) + '"/>');
      // the first 200 atoms
      out.push(text("num", X0 - 4, 194, v.n <= 200 ? (vi ? "các nguyên tử" : "the atoms") : (vi ? "200 nguyên tử đầu tiên" : "the first 200 atoms"), "start"));
      for (k = 0; k < Math.min(200, v.n); k++) {
        x = X0 + 4 + 9.2 * (k % 40); y = 206 + 11 * Math.floor(k / 40);
        out.push('<circle class="' + (ends(v.run)[k] * v.half > v.t ? "dot-a" : "gone") + '" r="3.4" cx="' + t.f2(x) + '" cy="' + y + '"/>');
      }
      return out.join("");
    },
  };
})());
