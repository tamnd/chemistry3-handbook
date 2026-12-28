/* Q2, chapter 4: the test surface as a land that can be turned, and the number of valleys in sight. See figure.yaml.
   The still twin is figs/Q2/q2-04-test-surface-in-space.py. */
chbFigure("test-surface-in-space", (function () {
  var W = 440, H = 300, TOP = 30, NX = 40, NY = 32, XR = [-1.65, 1.25], YR = [-0.25, 2.0];
  var VALLEYS = [[-0.5582, 1.4417], [-0.05, 0.4667], [0.6235, 0.028]];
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
  function sees(p, turn, tilt) {
    var a = turn * Math.PI / 180, e = tilt * Math.PI / 180, z = 0.011 * surface(p[0], p[1])[0], i, s, x, y;
    for (i = 1; i <= 300; i++) {
      s = 0.02 * i; x = p[0] + s * Math.cos(e) * Math.cos(a) / 2.2; y = p[1] + s * Math.cos(e) * Math.sin(a) / 2.2;
      if (x < XR[0] || x > XR[1] || y < YR[0] || y > YR[1]) return true;
      if (0.011 * Math.min(surface(x, y)[0], TOP) > z + s * Math.sin(e) + 0.01) return false;
    }
    return true;
  }
  var grid = null;
  function heights() {
    if (grid) return grid;
    grid = [];
    for (var j = 0; j <= NY; j++) for (var i = 0; i <= NX; i++) {
      var x = XR[0] + (XR[1] - XR[0]) * i / NX, y = YR[0] + (YR[1] - YR[0]) * j / NY;
      grid.push([x, y, Math.min(surface(x, y)[0], TOP)]);
    }
    return grid;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = VALLEYS.filter(function (p) { return sees(p, v.turn, v.tilt); }).length;
      return { seen: n, say: n === 3 ? "all" : n ? "some" : "none" };
    },
    draw: function (v, m, t) {
      var a = v.turn * Math.PI / 180, e = v.tilt * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), ce = Math.cos(e), se = Math.sin(e);
      function put(p) {
        var x = 2.2 * (p[0] + 0.2), y = 2.2 * (p[1] - 0.8), z = 0.011 * p[2] + 0.6, near = ca * x + sa * y;
        return [220 + 49 * (ca * y - sa * x), 165 - 49 * (ce * z - se * near), ce * near + se * z];
      }
      var g = heights(), q = g.map(put), cells = [], i, j, k;
      for (j = 0; j < NY; j++) for (i = 0; i < NX; i++) {
        k = j * (NX + 1) + i;
        var c = [k, k + 1, k + NX + 2, k + NX + 1];
        cells.push([c.reduce(function (s, n) { return s + q[n][2]; }, 0), c, (g[c[0]][2] + g[c[2]][2]) / 2]);
      }
      cells.sort(function (x, y) { return x[0] - y[0]; });
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      cells.forEach(function (c) {
        var s = Math.max(0, Math.min(1, (c[2] + 147) / 177)), col = [30 + 200 * s, 58 + 175 * s, 138 + 105 * s].map(Math.round).join(",");
        out.push('<path fill="rgb(' + col + ')" stroke="rgba(20,30,70,0.35)" stroke-width="0.4" d="M' +
          c[1].map(function (n) { return q[n][0].toFixed(1) + " " + q[n][1].toFixed(1); }).join("L") + 'Z"/>');
      });
      var name = t.lang === "vi" ? ["trái", "giữa", "phải"] : ["left", "middle", "right"];
      VALLEYS.forEach(function (p, n) {
        if (!sees(p, v.turn, v.tilt)) return;
        var s = put([p[0], p[1], surface(p[0], p[1])[0]]);
        out.push('<circle fill="#fff" cx="' + s[0].toFixed(1) + '" cy="' + s[1].toFixed(1) + '" r="3.5"/>');
        out.push('<text x="' + s[0].toFixed(1) + '" y="' + (s[1] - 7).toFixed(1) + '" text-anchor="middle" fill="#fff" font-size="12">' + name[n] + "</text>");
      });
      return out.join("");
    },
  };
})());
