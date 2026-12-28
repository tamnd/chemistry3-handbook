/* Q2, chapter 4: a walk with a fixed factor, chosen by the reader. See figure.yaml. The still twin is figs/Q2/q2-04-choose-the-step.py. */
chbFigure("choose-the-step", (function () {
  var W = 440, H = 316, XR = [-1.45, 0.05], YR = [0.55, 1.95], SCALE = 208, OX = 118, OY = 304;
  var LEVELS = [-140, -130, -120, -100, -80, -60, -40, -20, 0], BLUE = "#1D4ED8", GREEN = "#166534", RED = "#BE123C";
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
  function walk(factor) {
    var t = factor / 10000, x = -0.75, y = 0.8, path = [], h = NaN, k, s;
    for (k = 0; k <= 1000; k++) {
      s = surface(x, y);
      path.push([x, y]);
      if (k === 50) h = s[0];
      if (Math.hypot(s[1], s[2]) < 1e-3) return { path: path, h: h, say: k > 150 ? "slow" : "good" };
      x -= t * s[1]; y -= t * s[2];
    }
    return { path: path.slice(0, 1001), h: h, say: "swing" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var w = walk(v.factor); return { steps: w.path.length - 1, height: w.h, say: w.say }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = { slow: BLUE, good: GREEN, swing: RED }[m.say], p = walk(v.factor).path.slice(0, 400);
      var at = p.map(function (q) { return X(q[0]).toFixed(1) + " " + Y(q[1]).toFixed(1); });
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push("<path " + ink("stroke", "#93A4C8") + ' fill="none" stroke-width="1" d="' + map() + '"/>');
      out.push('<rect fill="none" stroke="currentColor" x="' + OX + '" y="' + (OY - 1.4 * SCALE) + '" width="' + 1.5 * SCALE + '" height="' + 1.4 * SCALE + '"/>');
      out.push("<path " + ink("stroke", c) + ' fill="none" stroke-width="1.4" d="M' + at.join("L") + '"/>');
      out.push(at.map(function (q) { q = q.split(" "); return "<circle " + ink("fill", c) + ' cx="' + q[0] + '" cy="' + q[1] + '" r="2"/>'; }).join(""));
      out.push('<circle fill="currentColor" cx="' + X(-0.75).toFixed(1) + '" cy="' + Y(0.8).toFixed(1) + '" r="4.5"/>');
      out.push(text(X(-0.75), Y(0.8) + 18, vi ? "bắt đầu" : "start"));
      out.push(text(8, 30, vi ? "hệ số" : "factor", "start"));
      out.push(text(8, 48, t.num(v.factor / 10000, 5), "start"));
      return out.join("");
    },
  };
})());
