/* Q1, chapter 5: the nine shapes of the angle for s, p and d, to turn; see figure.yaml. The length of an arm is the size of the function in that direction. */
chbFigure("turn-the-shape", (function () {
  var S = chbSpace, W = 400, H = 280, NT = 28, NP = 48, R = 104;
  var FORMS = [["s", "", 0, function () { return 1; }], ["p", "x", 1, function (x) { return x; }], ["p", "y", 1, function (x, y) { return y; }], ["p", "z", 1, function (x, y, z) { return z; }],
    ["d", "xy", 2, function (x, y) { return 2 * x * y; }], ["d", "xz", 2, function (x, y, z) { return 2 * x * z; }], ["d", "yz", 2, function (x, y, z) { return 2 * y * z; }],
    ["d", "x²−y²", 2, function (x, y) { return x * x - y * y; }], ["d", "z²", 2, function (x, y, z) { return (3 * z * z - 1) / 2; }]];
  var BLUE = [37, 99, 235], ORANGE = [234, 108, 16];

  function shade(rgb, light) {                                  // light from 0 to 1: darker at the rim, paler toward the eye
    return "rgb(" + rgb.map(function (c) { return Math.round(light < 0.6 ? c * (0.55 + 0.75 * light) : c + (255 - c) * (light - 0.6) * 0.75); }).join(",") + ")";
  }
  function toward(v) {                                          // the direction from the centre to the eye, in the axes of the atom
    var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180;
    return [Math.cos(b) * Math.cos(a), -Math.cos(b) * Math.sin(a), Math.sin(b)];
  }
  function axis(d, name, o, t) {                                // three pieces: the part in front and the part behind stand at their own depth
    var out = [], k, p, q;
    function at(s) { return S.place([s * d[1], s * d[2], s * d[0]], o, true); }
    for (k = -12; k < 12; k++) {
      p = at(k / 10);
      q = at((k + 1) / 10);
      out.push({ z: (p.z + q.z) / 2, svg: S.line([p.x, p.y], [q.x, q.y], "axis", t.f2) });
    }
    p = at(1.3);
    out.push({ z: p.z, svg: '<text class="lab it" x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 4) + '" text-anchor="middle">' + name + "</text>" });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var f = FORMS[v.shape - 1], y = f[3].apply(null, toward(v));
      if (Math.abs(y) < 1e-12) y = 0;
      return { value: y, nodes: f[2], say: f[2] === 0 ? "ball" : Math.abs(y) < 0.02 ? "node" : y > 0 ? "plus" : "minus" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 140, scale: R }, f = FORMS[v.shape - 1], net = [], i, j, pieces = [];
      for (i = 0; i <= NT; i++) {
        net.push([]);
        for (j = 0; j <= NP; j++) {
          var a = Math.PI * i / NT, b = 2 * Math.PI * j / NP, x = Math.sin(a) * Math.cos(b), y = Math.sin(a) * Math.sin(b), z = Math.cos(a), h = f[3](x, y, z), r = Math.abs(h);
          var p = S.place([r * y, r * z, r * x], o, true);
          net[i].push([p.x, p.y, R * p.z, h]);
        }
      }
      for (i = 0; i < NT; i++) {
        for (j = 0; j < NP; j++) {
          var c = [net[i][j], net[i + 1][j], net[i + 1][j + 1], net[i][j + 1]], u = [0, 1, 2].map(function (k) { return c[2][k] - c[0][k]; }), w = [0, 1, 2].map(function (k) { return c[3][k] - c[1][k]; });
          var n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], len = Math.hypot(n[0], n[1], n[2]), sum = c[0][3] + c[1][3] + c[2][3] + c[3][3];
          if (len < 0.02) continue;
          var tone = shade(sum >= 0 ? BLUE : ORANGE, Math.abs(n[2]) / len);
          pieces.push({ z: (c[0][2] + c[1][2] + c[2][2] + c[3][2]) / 4 / R, svg: '<path fill="' + tone + '" stroke="' + tone + '" stroke-width="0.6" d="M' + c.map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + 'Z"/>' });
        }
      }
      pieces = pieces.concat(axis([1, 0, 0], "x", o, t), axis([0, 1, 0], "y", o, t), axis([0, 0, 1], "z", o, t));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="12" y="24" style="font-size:16px">' + f[0] + '<tspan dy="4" style="font-size:11px">' + f[1] + "</tspan></text>";
    },
  };
})());
