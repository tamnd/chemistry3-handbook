/* Q2, chapter 5: the way over two passes on the map and as a profile. See figure.yaml. The still twin is figs/Q2/q2-05-profile-of-the-way.py. */
chbFigure("profile-of-the-way", (function () {
  var W = 440, H = 372, RED = "#BE123C";
  var XR = [-1.55, 1.2], YR = [-0.3, 1.75], SCALE = 104, OX = 77, OY = 222;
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
  function down(top, side) {
    var a = soft(surface(top[0], top[1])), p, path, s, h, k, q;
    if (a[0] > 0) a = [-a[0], -a[1]];
    p = [top[0] + side * 0.01 * a[0], top[1] + side * 0.01 * a[1]]; path = [top, p];
    for (;;) {
      s = surface(p[0], p[1]); k = 0.005 / Math.hypot(s[1], s[2]);
      h = surface(p[0] - k * s[1], p[1] - k * s[2]); k = 0.01 / Math.hypot(h[1], h[2]);
      q = [p[0] - k * h[1], p[1] - k * h[2]];
      if (surface(q[0], q[1])[0] >= s[0]) return path;
      p = q; path.push(p);
    }
  }
  var HIGH = [-0.82200156, 0.6243128], LOW = [0.21248658, 0.29298833], way = null;
  function all() {
    if (way) return way;
    var a = down(HIGH, 1), b = down(HIGH, -1), c = down(LOW, 1), d = down(LOW, -1), p = a.slice().reverse().concat(b.slice(1));
    way = { zero: a.length - 1, middle: p.length - 1, low: p.length + c.length - 2 };
    way.p = p.concat(c.slice().reverse().slice(1), d.slice(1));
    way.h = way.p.map(function (q) { return surface(q[0], q[1])[0]; });
    return way;
  }
  function PX(i) { return 40 + 380 * i / (all().p.length - 1); }
  function PY(h) { return 352 - (h + 150) * 0.95; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = all(), i = Math.round(v.s) + w.zero;
      var say = i < 3 ? "left" : i < w.zero ? "up" : i === w.zero ? "high" : i < w.middle - 2 ? "gentle" : i < w.middle + 3 ? "middle" : i <= w.low ? "low" : "right";
      return { length: 0.01 * Math.round(v.s), height: w.h[i], say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = all(), i = Math.round(v.s) + w.zero, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', box()];
      out.push('<path fill="none" stroke="currentColor" stroke-width="2.4" d="M' + w.p.map(function (q) { return X(q[0]).toFixed(1) + " " + Y(q[1]).toFixed(1); }).join("L") + '"/>');
      out.push('<path fill="none" stroke="currentColor" stroke-width="2.4" d="M' + w.h.map(function (h, k) { return PX(k).toFixed(1) + " " + PY(h).toFixed(1); }).join("L") + '"/>');
      out.push('<path fill="none" stroke="currentColor" stroke-width="1" d="M40 238V358H424"/>');
      out.push(cross(HIGH, "#7C3AED"), cross(LOW, "#7C3AED"));
      out.push(text(PX(w.zero), PY(w.h[w.zero]) - 12, vi ? "đèo cao" : "high pass"), text(PX(w.low), PY(w.h[w.low]) - 12, vi ? "đèo thấp" : "low pass"));
      out.push(text(46, 250, vi ? "độ cao" : "height", "start"));
      [[X(w.p[i][0]), Y(w.p[i][1])], [PX(i), PY(w.h[i])]].forEach(function (q) { out.push("<circle " + ink("fill", RED) + ' r="7" cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '"/>'); });
      return out.join("");
    },
  };
})());
