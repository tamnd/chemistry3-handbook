/* Q2, chapter 5: a walk to a pass, step by step. See figure.yaml. The still twin is figs/Q2/q2-05-walk-uphill.py. */
chbFigure("walk-uphill", (function () {
  var W = 440, H = 322, C = { way: "#7C3AED", high: "#7C3AED", low: "#C2410C", never: "#475569" }, HIGH = [-0.822, 0.6243], LOW = [0.2125, 0.293];
  var XR = [-2.25, 1.25], YR = [-0.35, 2.4], SCALE = 114, OX = 20, OY = 318;
  var LEVELS = [-140, -120, -100, -80, -60, -40, -20, 0, 40, 80, 160];
  var T = [[-200, -1, 0, -10, 1, 0], [-100, -1, 0, -10, 0, 0.5], [-170, -6.5, 11, -6.5, -0.5, 1.5], [15, 0.7, 0.6, 0.7, -1, 1]];
  // height, two slopes and three curvatures of the surface of Mueller and Brown
  function surface(x, y) {
    var s = [0, 0, 0, 0, 0, 0];
    T.forEach(function (t) {
      var u = x - t[4], v = y - t[5], w = t[0] * Math.exp(t[1] * u * u + t[2] * u * v + t[3] * v * v), a = 2 * t[1] * u + t[2] * v, b = t[2] * u + 2 * t[3] * v;
      s[0] += w; s[1] += w * a; s[2] += w * b; s[3] += w * (a * a + 2 * t[1]); s[4] += w * (a * b + t[2]); s[5] += w * (b * b + 2 * t[3]);
    });
    return s;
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
  function box() {
    return "<path " + ink("stroke", "#93A4C8") + ' fill="none" stroke-width="1" d="' + map() + '"/><rect fill="none" stroke="currentColor" x="' + OX + '" y="' + Y(YR[1]).toFixed(1) + '" width="' + (SCALE * (XR[1] - XR[0])).toFixed(1) + '" height="' + (SCALE * (YR[1] - YR[0])).toFixed(1) + '"/>';
  }
  // the soft direction: along it the land bends least
  function soft(s) { var a = Math.atan2(2 * s[4], s[3] - s[5]) / 2; return [-Math.sin(a), Math.cos(a)]; }
  function cross(p, hex) {
    var x = X(p[0]), y = Y(p[1]);
    return "<path " + ink("stroke", hex) + ' stroke-width="2.4" fill="none" d="M' + (x - 5).toFixed(1) + " " + (y - 5).toFixed(1) + "l10 10m0 -10l-10 10" + '"/>';
  }
  function next(p) {
    var s = surface(p[0], p[1]), a = soft(s), b = [a[1], -a[0]], mid = (s[3] + s[5]) / 2, half = Math.hypot((s[3] - s[5]) / 2, s[4]);
    var up = (s[1] * a[0] + s[2] * a[1]) / Math.abs(mid - half), dn = -(s[1] * b[0] + s[2] * b[1]) / Math.abs(mid + half);
    var d = [up * a[0] + dn * b[0], up * a[1] + dn * b[1]], n = Math.hypot(d[0], d[1]), f = n > 0.1 ? 0.1 / n : 1;
    return [p[0] + f * d[0], p[1] + f * d[1]];
  }
  function walk(v) {
    var path = [[v.x, v.y]], s = surface(v.x, v.y);
    while (path.length <= v.k && Math.hypot(s[1], s[2]) >= 1e-3) {
      var p = next(path[path.length - 1]);
      path.push(p); s = surface(p[0], p[1]);
    }
    return { path: path, over: Math.hypot(s[1], s[2]) < 1e-3, height: s[0] };
  }
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = walk(v), p = w.path[w.path.length - 1];
      return { step: w.path.length - 1, height: w.height, say: w.over && far(p, HIGH) < 0.02 ? "high" : w.over && far(p, LOW) < 0.02 ? "low" : v.k > 39 ? "never" : "way" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = C[m.say], w = walk(v).path, inside = w.filter(function (p) { return p[0] > XR[0] && p[0] < XR[1] && p[1] > YR[0] && p[1] < YR[1]; });
      var p = inside.map(function (q) { return [X(q[0]), Y(q[1])]; }), z = p[p.length - 1];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', box(), cross(HIGH, "#7C3AED"), cross(LOW, "#C2410C")];
      [[-0.5582, 1.4417], [-0.05, 0.4667], [0.6235, 0.028]].forEach(function (q) { out.push('<circle fill="none" stroke="currentColor" stroke-width="1.6" r="4" cx="' + X(q[0]).toFixed(1) + '" cy="' + Y(q[1]).toFixed(1) + '"/>'); });
      out.push("<path " + ink("stroke", c) + ' fill="none" stroke-width="2" d="M' + p.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '"/>');
      p.slice(1).forEach(function (q) { out.push("<circle " + ink("fill", c) + ' cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="2.4"/>'); });
      out.push('<circle fill="currentColor" cx="' + p[0][0].toFixed(1) + '" cy="' + p[0][1].toFixed(1) + '" r="4.5"/>');
      out.push("<circle " + ink("fill", c) + ' cx="' + z[0].toFixed(1) + '" cy="' + z[1].toFixed(1) + '" r="6.5"/>');
      out.push(cross([-2.13, -0.05], "#475569") + text(X(-2.13) + 11, Y(-0.05) + 5, vi ? "đèo" : "a pass", "start"));
      out.push('<circle fill="none" stroke="currentColor" stroke-width="1.6" r="4" cx="' + X(-2.13).toFixed(1) + '" cy="' + Y(-0.21).toFixed(1) + '"/>' + text(X(-2.13) + 11, Y(-0.21) + 5, vi ? "thung lũng" : "a valley", "start"));
      return out.join("");
    },
  };
})());
