/* O3, chapter 12: the buffer test flask after flask, with the band of the lines that fit; see figure.yaml. */
chbFigure("buffer-test-by-step", (function () {
  var W = 440, H = 236, Q = [0.02, 0.04, 0.06, 0.08], K = [1.4, 1.8, 2.2, 2.6], ORANGE = "#B45309", GREEN = "#0F6868";
  function X(q) { return 196 + 2200 * q; }
  function Y(k) { return 196 - 42 * k; }

  // all lines through the bars: the corners of their room come from pairs of ends
  function fits(n, error) {
    var ends = [], good = [];
    for (var i = 0; i < n; i++) [-1, 1].forEach(function (s) { ends.push([Q[i], K[i] * (1 + s * error / 100)]); });
    ends.forEach(function (p, a) {
      ends.slice(a + 1).forEach(function (r) {
        if (p[0] === r[0]) return;
        var b = (r[1] - p[1]) / (r[0] - p[0]), c = p[1] - b * p[0], ok = true;
        for (var i = 0; i < n; i++) ok = ok && Math.abs(c + b * Q[i] - K[i]) <= K[i] * error / 100 * (1 + 1e-9);
        if (ok) good.push([c, b]);
      });
    });
    return good;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = fits(v.flasks, v.error).map(function (g) { return g[1]; }), low = Math.min.apply(null, b), high = Math.max.apply(null, b);
      return { low: low, high: high, say: (high - low) / 40 > 0.2001 ? "wide" : "narrow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], late = [], good = fits(v.flasks, v.error), up = [], down = [], i;
      function text(cls, x, y, s, anchor, colour) {
        late.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      for (i = 0; i <= 50; i++) {
        var q = 0.002 * i, k = good.map(function (g) { return g[0] + g[1] * q; });
        up.push(t.f2(X(q)) + " " + t.f2(Y(Math.max.apply(null, k))));
        down.unshift(t.f2(X(q)) + " " + t.f2(Y(Math.min.apply(null, k))));
      }
      out.push('<path d="M' + up.concat(down).join("L") + 'Z" fill="' + GREEN + '" fill-opacity="0.22"/>');
      out.push('<path class="axis" d="M196 22V196H422"/>');
      [0, 0.02, 0.04, 0.06, 0.08, 0.1].forEach(function (q) { text("num", X(q), 210, t.num(q, q ? 2 : 0), "middle"); });
      [0, 1, 2, 3, 4].forEach(function (k) { text("num", 190, Y(k) + 3.5, String(k), "end"); });
      text("num", X(0.05), 228, "[HA], mol/L", "middle");
      text("num", 168, 14, vi ? "k theo 0,001 1/s" : "k in 0.001 1/s", "start");
      for (i = 0; i < 4; i++) {
        var on = i < v.flasks, x = 24 + 38 * i;
        out.push('<path class="glass" style="' + (on ? "" : "stroke-opacity:.3") + '" d="M' + (x - 4) + " 78V92L" + (x - 16) + " 128H" + (x + 16) + "L" + (x + 4) + ' 92V78"/>');
        if (on) out.push('<path d="M' + (x - 10) + " 111L" + (x - 15) + " 127H" + (x + 15) + "L" + (x + 10) + ' 111Z" fill="' + ORANGE + '" fill-opacity="' + (0.2 + 0.2 * i) + '"/>');
        text("num", x, 144, t.num(Q[i], 2), "middle");
        if (on) {
          var e = 42 * K[i] * v.error / 100;
          out.push('<path d="M' + X(Q[i]) + " " + t.f2(Y(K[i]) - e) + "V" + t.f2(Y(K[i]) + e) + '" stroke="' + ORANGE + '" stroke-width="1.6"/>');
          out.push('<circle cx="' + X(Q[i]) + '" cy="' + t.f2(Y(K[i])) + '" r="3.8" fill="' + ORANGE + '"/>');
        }
      }
      text("num", 81, 160, vi ? "HA trong bình, mol/L" : "HA in the flask, mol/L", "middle");
      text("num", 8, 228, vi ? "mô hình" : "model", "start");
      return out.join("") + late.join("");
    },
  };
})());
