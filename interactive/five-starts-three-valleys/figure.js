/* Q2, chapter 4: choose a start and see the valley where the walk ends. See figure.yaml. The still twin is figs/Q2/q2-04-five-starts-three-valleys.py. */
chbFigure("five-starts-three-valleys", (function () {
  var W = 440, H = 316, XR = [-1.7, 1.3], YR = [-0.4, 2.1], SCALE = 120, OX = 40, OY = 308;
  var LEVELS = [-140, -120, -100, -80, -60, -40, -20, 0, 40, 80, 160], C = { left: "#1D4ED8", middle: "#B45309", right: "#166534" };
  var ENDS = { left: [-0.5582, 1.4417], middle: [-0.05, 0.4667], right: [0.6235, 0.028] };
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
  function walk(x, y) {
    var path = [[x, y]], a = 0.001, b = 0, d = 0.001, s = surface(x, y), e = s[0], gx = s[1], gy = s[2];
    while (path.length <= 500 && Math.hypot(gx, gy) >= 1e-3) {
      var sx = -(a * gx + b * gy), sy = -(b * gx + d * gy), n = Math.hypot(sx, sy), t = 1;
      if (n > 0.2) { sx = sx * 0.2 / n; sy = sy * 0.2 / n; }
      while (surface(x + t * sx, y + t * sy)[0] > e + 1e-4 * t * (gx * sx + gy * sy) && t > 1e-8) t /= 2;
      sx *= t; sy *= t; x += sx; y += sy;
      s = surface(x, y);
      var yx = s[1] - gx, yy = s[2] - gy, ys = yx * sx + yy * sy;
      e = s[0]; gx = s[1]; gy = s[2];
      path.push([x, y]);
      if (ys > 1e-12) {
        var wx = a * yx + b * yy, wy = b * yx + d * yy, k = (1 + (yx * wx + yy * wy) / ys) / ys;
        a += k * sx * sx - 2 * wx * sx / ys; b += k * sx * sy - (wx * sy + wy * sx) / ys; d += k * sy * sy - 2 * wy * sy / ys;
      }
    }
    return path;
  }
  function valley(p) {
    return Object.keys(ENDS).reduce(function (q, k) {
      function far(n) { return Math.hypot(ENDS[n][0] - p[0], ENDS[n][1] - p[1]); }
      return far(k) < far(q) ? k : q;
    }, "left");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var p = walk(v.x, v.y), z = p[p.length - 1]; return { steps: p.length - 1, height: surface(z[0], z[1])[0], say: valley(z) }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = C[m.say], p = walk(v.x, v.y).map(function (q) { return [X(q[0]).toFixed(1), Y(q[1]).toFixed(1)]; });
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push("<path " + ink("stroke", "#93A4C8") + ' fill="none" stroke-width="1" d="' + map() + '"/>');
      out.push('<rect fill="none" stroke="currentColor" x="' + OX + '" y="' + (OY - 2.5 * SCALE) + '" width="' + 3 * SCALE + '" height="' + 2.5 * SCALE + '"/>');
      Object.keys(ENDS).forEach(function (k) {
        out.push("<circle " + ink("fill", C[k]) + ' cx="' + X(ENDS[k][0]).toFixed(1) + '" cy="' + Y(ENDS[k][1]).toFixed(1) + '" r="' + (k === m.say ? 7 : 4) + '"/>');
      });
      out.push("<path " + ink("stroke", c) + ' fill="none" stroke-width="2" d="M' + p.map(function (q) { return q.join(" "); }).join("L") + '"/>');
      p.slice(1).forEach(function (q) { out.push("<circle " + ink("fill", c) + ' cx="' + q[0] + '" cy="' + q[1] + '" r="2.4"/>'); });
      out.push('<circle fill="currentColor" cx="' + p[0][0] + '" cy="' + p[0][1] + '" r="5"/>');
      out.push(text(Math.min(X(v.x), 370), Y(v.y) + (v.y < -0.1 ? -10 : 19), vi ? "bắt đầu" : "start"));
      return out.join("");
    },
  };
})());
