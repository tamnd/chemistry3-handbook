/* O3, chapter 13: fifty balls at a fork behind one pass. See figure.yaml. */
chbFigure("slant-of-the-start", (function () {

  var W = 460, H = 300, X0 = 20, YM = 140, K = 100, BLUE = "#1D4ED8", ORANGE = "#B45309", INK = "#334155", MAP = "";       // K: pixels for 1 Å
  var DRIFT = 5.2738821404;                                        // Å/ps, the mean speed over the pass
  // The fifty starts without a slant: speed over the pass and across it in Å/ps, and the place across it in Å.
  var STARTS = [
    [0.597, -2.098, -0.063], [1.039, 6.119, -0.227], [1.348, 0.477, 0.246], [1.603, -4.131, 0.074], [1.828, 3.266, -0.053], [2.031, -1.075, -0.209],
    [2.221, -8.899, 0.268], [2.399, 1.455, 0.085], [2.569, -2.795, -0.043], [2.732, 4.766, -0.193], [2.889, -0.112, 0.294], [3.042, -5.22, 0.096],
    [3.192, 2.521, -0.033], [3.338, -1.696, -0.178], [3.483, 7.441, 0.326], [3.625, 0.844, 0.107], [3.766, -3.578, -0.023], [3.906, 3.782, -0.164],
    [4.045, -0.703, 0.369], [4.184, -6.854, 0.119], [4.323, 1.848, -0.013], [4.462, -2.357, -0.15], [4.601, 5.534, 0.44], [4.742, 0.251, 0.131],
    [4.883, -4.511, -0.003], [5.026, 2.97, -0.137], [5.171, -1.309, -0.535], [5.318, 11.137, 0.143], [5.467, 1.219, 0.007], [5.619, -3.081, -0.125],
    [5.775, 4.362, -0.403], [5.934, -0.337, 0.156], [6.097, -5.744, 0.017], [6.266, 2.257, -0.113], [6.44, -1.943, -0.348], [6.621, 6.55, 0.17],
    [6.809, 0.617, 0.027], [7.007, -3.912, -0.102], [7.214, 3.457, -0.311], [7.434, -0.932, 0.184], [7.669, -7.891, 0.037], [7.922, 1.603, -0.091],
    [8.197, -2.624, -0.282], [8.5, 5.04, 0.2], [8.841, 0.027, 0.047], [9.234, -4.933, -0.08], [9.704, 2.689, -0.258], [10.3, -1.547, 0.217],
    [11.144, 8.222, 0.058], [12.771, 0.987, -0.069]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  // The lines of equal height: each small square of the map is cut at the height, and the cuts are joined to short lines.
  function contours(f, x0, x1, y0, y1, n, levels, X, Y) {
    var g = [], out = [], i, j, k;
    for (i = 0; i <= n; i++) for (g[i] = [], j = 0; j <= n; j++) g[i][j] = f(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n);
    for (k = 0; k < levels.length; k++) {
      var h = levels[k], d = "";
      for (i = 0; i < n; i++) for (j = 0; j < n; j++) {
        var c = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], cut = [], q;
        for (q = 0; q < 4; q++) {
          var a = c[q], b = c[(q + 1) % 4], u = g[a[0]][a[1]] - h, w = g[b[0]][b[1]] - h;
          if ((u < 0) !== (w < 0)) cut.push([a[0] + (b[0] - a[0]) * u / (u - w), a[1] + (b[1] - a[1]) * u / (u - w)]);
        }
        for (q = 0; q + 1 < cut.length; q += 2)
          d += "M" + X(x0 + (x1 - x0) * cut[q][0] / n).toFixed(1) + " " + Y(y0 + (y1 - y0) * cut[q][1] / n).toFixed(1) +
               "L" + X(x0 + (x1 - x0) * cut[q + 1][0] / n).toFixed(1) + " " + Y(y0 + (y1 - y0) * cut[q + 1][1] / n).toFixed(1);
      }
      out.push('<path fill="none" stroke-width="0.9" stroke-opacity="0.75" ' + ink("stroke", k < levels.length / 2 ? "#0F766E" : "#B45309") + ' d="' + d + '"/>');
    }
    return out.join("");
  }

  function step(x, at, wide) { var u = Math.tanh((x - at) / wide); return [(1 + u) / 2, (1 - u * u) / (2 * wide)]; }
  // The height above the pass in kJ/mol, and the slopes along the way and across it.
  function fork(x, y) {
    var g = Math.exp(-x * x / 0.25), d = step(x, 1, 0.7), s = step(x, 0.9, 0.35), k = 60 - 140 * s[0];
    return [40 * (g - 1) - 60 * d[0] + 60 * step(0, 1, 0.7)[0] + k * y * y / 2 + 25 * y * y * y * y, -8 * x * 40 * g - 60 * d[1] - 140 * s[1] * y * y / 2, k * y + 100 * y * y * y];
  }
  function fall(vx, vy, y) {
    var dt = 0.001, k = 50 * dt / 14, x = 0, t = 0, n = 0, f = fork(x, y), way = [[x, y]];
    while (t < 3 && x < 3) {
      vx -= f[1] * k;
      vy -= f[2] * k;
      x += vx * dt;
      y += vy * dt;
      f = fork(x, y);
      vx -= f[1] * k;
      vy -= f[2] * k;
      t += dt;
      if (++n % 8 === 0) way.push([x, y]);
    }
    way.push([x, y]);
    return way;
  }
  function X(x) { return X0 + K * (Math.min(Math.max(x, -0.6), 3.05) + 0.6); }
  function Y(y) { return YM - 0.85 * K * Math.min(Math.max(y, -1.3), 1.3); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var add = Math.tan(v.slant * Math.PI / 180) * DRIFT, ways = STARTS.map(function (s) { return fall(s[0], s[1] + add, s[2]); });
      var left = ways.filter(function (w) { return w[w.length - 1][1] > 0; }).length;
      return { left: left, ways: ways, say: left > 25 ? "toleft" : left < 25 ? "toright" : "even" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], a = v.slant * Math.PI / 180;
      if (!MAP) MAP = contours(function (x, y) { return fork(x, y)[0]; }, -0.6, 3.05, -1.3, 1.3, 56, [-110, -100, -90, -80, -70, -60, -50, -40, -30, -20, -10, 0, 10, 20], X, Y);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', MAP);
      m.ways.forEach(function (w) {
        var l = w[w.length - 1][1] > 0;
        out.push('<path fill="none" stroke-width="1"' + (l ? "" : ' stroke-dasharray="4 3"') + " " + ink("stroke", l ? BLUE : ORANGE) + ' d="M' + w.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L") + '"/>');
      });
      out.push('<rect fill="none" stroke-width="1" ' + ink("stroke", INK) + ' x="' + X(-0.6) + '" y="' + Y(1.3).toFixed(1) + '" width="' + (3.65 * K).toFixed(1) + '" height="' + (2.21 * K).toFixed(1) + '"/>');
      out.push(line("", X(0) - 44 * Math.cos(a), Y(0) + 44 * Math.sin(a), X(0), Y(0), ' stroke-width="3.4" ' + ink("stroke", INK)), '<circle ' + ink("fill", INK) + ' cx="' + X(0) + '" cy="' + YM + '" r="5"/>');
      out.push(text("lab", 422, Y(0.89) - 4, vi ? "trái" : "left"), text("lab", 422, Y(0.89) + 16, String(m.left)));
      out.push(text("lab", 422, Y(-0.89) - 4, vi ? "phải" : "right"), text("lab", 422, Y(-0.89) + 16, String(50 - m.left)));
      out.push(text("lab", X(1.2), 276, vi ? "nhìn từ trên xuống, qua đèo sang phải; mô hình" : "seen from above, over the pass to the right; model"));
      return out.join("");
    },
  };
})());
