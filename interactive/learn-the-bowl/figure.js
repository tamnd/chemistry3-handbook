/* Q2, chapter 4: the valley in the notebook takes shape. See figure.yaml. The still twin is figs/Q2/q2-04-learn-the-bowl.py. */
chbFigure("learn-the-bowl", (function () {
  var W = 440, H = 246, XR = [-1.3, -0.2], YR = [0.65, 1.8], SCALE = 188, OX = 8, OY = 232, LEVELS = [-140, -130, -120, -100, -80, -60, -40, -20, 0];
  var BLUE = "#1D4ED8", GREY = "#6B7280";
  // the guess after each step (xx, xy, yy), and the places of the walk
  var GUESS = [[1000.0, -0.0, 1000.0], [2156.9, -362.3, 423.5], [2830.4, -1779.2, 1397.9], [1655.6, -1677.3, 1984.3], [1520.0, -1386.1, 1817.9], [2093.7, -1661.4, 1932.9], [2128.9, -1617.6, 1885.2], [1986.3, -1560.8, 1952.0], [2225.2, -1826.8, 2237.5]];
  var PATH = [[-1.0, 0.8],
    [-1.04632, 0.94881],
    [-0.976, 1.13604],
    [-0.84126, 1.28384],
    [-0.68043, 1.40273], [-0.4945, 1.47642], [-0.56525, 1.43547], [-0.55814, 1.44217], [-0.5582, 1.44169], [-0.55822, 1.44173]];
  var TRUE = [2241.1, -1828.8, 2237.6];
  var T = [[-200, -1, 0, -10, 1, 0], [-100, -1, 0, -10, 0, 0.5], [-170, -6.5, 11, -6.5, -0.5, 1.5], [15, 0.7, 0.6, 0.7, -1, 1]];
  // height and the two slopes of the surface of Mueller and Brown
  function surface(x, y) {
    var e = 0, gx = 0, gy = 0;
    T.forEach(function (t) {
      var u = x - t[4], v = y - t[5], w = t[0] * Math.exp(t[1] * u * u + t[2] * u * v + t[3] * v * v);
      e += w; gx += w * (2 * t[1] * u + t[2] * v); gy += w * (t[2] * u + 2 * t[3] * v);
    });
    return [e, gx, gy];
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function X(x) { return OX + SCALE * (x - XR[0]); }
  function Y(y) { return OY - SCALE * (y - YR[0]); }
  // lines of equal height by marching squares, computed once
  var lines = null;
  function map() {
    if (lines) return lines;
    var n = 64, m = 54, z = [], i, j, d = "";
    function px(i) { return XR[0] + (XR[1] - XR[0]) * i / n; }
    function py(j) { return YR[0] + (YR[1] - YR[0]) * j / m; }
    for (j = 0; j <= m; j++) { z.push([]); for (i = 0; i <= n; i++) z[j].push(surface(px(i), py(j))[0]); }
    LEVELS.forEach(function (h) {
      for (j = 0; j < m; j++) for (i = 0; i < n; i++) {
        var c = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], cut = [], k;
        for (k = 0; k < 4; k++) {
          var a = c[k], b = c[(k + 1) % 4], p = z[a[1]][a[0]] - h, q = z[b[1]][b[0]] - h, s = p / (p - q);
          if (p < 0 !== q < 0) cut.push(X(px(a[0] + s * (b[0] - a[0]))).toFixed(1) + " " + Y(py(a[1] + s * (b[1] - a[1]))).toFixed(1));
        }
        for (k = 0; k + 1 < cut.length; k += 2) d += "M" + cut[k] + "L" + cut[k + 1];
      }
    });
    return (lines = d);
  }
  // main curvatures of a table of two by two, and the angle of the soft direction
  function main(b) {
    var mean = (b[0] + b[2]) / 2, half = (b[0] - b[2]) / 2, far = Math.hypot(half, b[1]);
    return [mean - far, mean + far, 0.5 * Math.atan2(b[1], half) + Math.PI / 2];
  }
  function off(k) {
    if (k === 0) return 0;
    var d = Math.abs(main(GUESS[k])[2] - main(TRUE)[2]) % Math.PI;
    return Math.min(d, Math.PI - d) * 180 / Math.PI;
  }
  function ellipse(b, cx, cy, size) {
    var m = main(b), d = [], i, u, w;
    for (i = 0; i < 72; i++) {
      u = size / Math.sqrt(m[0]) * Math.cos(i * Math.PI / 36); w = size / Math.sqrt(m[1]) * Math.sin(i * Math.PI / 36);
      d.push((cx + u * Math.cos(m[2]) - w * Math.sin(m[2])).toFixed(1) + " " + (cy - u * Math.sin(m[2]) - w * Math.cos(m[2])).toFixed(1));
    }
    return "M" + d.join("L") + "Z";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.step), m = main(GUESS[k]), a = off(k), soft = main(TRUE)[0];
      return { soft: m[0], stiff: m[1], off: a, say: k === 0 ? "circle" : a > 5 || Math.abs(m[0] / soft - 1) > 0.1 ? "learning" : "fits" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = Math.round(v.step), i, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push("<path " + ink("stroke", "#93A4C8") + ' fill="none" stroke-width="1" d="' + map() + '"/>');
      out.push('<rect fill="none" stroke="currentColor" x="' + OX + '" y="' + (OY - 1.15 * SCALE).toFixed(1) + '" width="' + (1.1 * SCALE).toFixed(1) + '" height="' + (1.15 * SCALE).toFixed(1) + '"/>');
      var p = PATH.slice(0, k + 1).map(function (q) { return [X(q[0]).toFixed(1), Y(q[1]).toFixed(1)]; });
      out.push("<path " + ink("stroke", BLUE) + ' fill="none" stroke-width="1.8" d="M' + p.map(function (q) { return q.join(" "); }).join("L") + '"/>');
      for (i = 0; i <= k; i++) out.push("<circle " + ink("fill", BLUE) + ' cx="' + p[i][0] + '" cy="' + p[i][1] + '" r="' + (i === k ? 5 : 2.6) + '"/>');
      out.push("<path " + ink("fill", GREY) + ' fill-opacity="0.35" d="' + ellipse(TRUE, 328, 122, 1250) + '"/>');
      out.push("<path " + ink("stroke", BLUE) + ' fill="none" stroke-width="2.4" d="' + ellipse(GUESS[k], 328, 122, 1250) + '"/>');
      out.push(text(328, 20, vi ? "xám: thung lũng thật" : "grey: the true valley"));
      out.push(text(328, 238, vi ? "xanh: phỏng đoán trong sổ" : "blue: the guess in the notebook"));
      return out.join("");
    },
  };
})());
