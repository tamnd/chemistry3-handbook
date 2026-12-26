/* F6, chapter 8: two simple crystals that are mirror images. The left one turns, the right one stands still. See figure.yaml. */
chbFigure("mirror-crystals", (function () {
  var S = chbSpace, W = 440, H = 250, SIZE = [1, 1.35, 0.72], CUT = 2.25, TURN = -30, TILT = 25, HAND = { 1: "#0F6868", "-1": "#B45309" };

  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  /* the walls of a box, and four small faces on corners that share no edge: those whose three signs give the product m */
  function build(m) {
    var walls = [], points = [];
    [0, 1, 2].forEach(function (k) { [1, -1].forEach(function (s) { var n = [0, 0, 0]; n[k] = s / SIZE[k]; walls.push({ n: n, d: 1, small: false }); }); });
    [1, -1].forEach(function (a) { [1, -1].forEach(function (b) { walls.push({ n: [a / SIZE[0], b / SIZE[1], a * b * m / SIZE[2]], d: CUT, small: true }); }); });
    for (var i = 0; i < 10; i++) for (var j = i + 1; j < 10; j++) for (var k = j + 1; k < 10; k++) {
      var A = walls[i], B = walls[j], C = walls[k], u = cross(B.n, C.n), v = cross(C.n, A.n), w = cross(A.n, B.n), det = dot(A.n, u);
      if (Math.abs(det) < 1e-9) continue;
      var p = [0, 1, 2].map(function (c) { return (A.d * u[c] + B.d * v[c] + C.d * w[c]) / det; });
      if (walls.every(function (f) { return dot(f.n, p) <= f.d + 1e-9; }) && !points.some(function (o) { return Math.hypot(o[0] - p[0], o[1] - p[1], o[2] - p[2]) < 1e-6; })) points.push(p);
    }
    return walls.map(function (f) {
      var l = Math.hypot(f.n[0], f.n[1], f.n[2]), n = f.n.map(function (c) { return c / l; }), on = points.filter(function (p) { return Math.abs(dot(f.n, p) - f.d) < 1e-7; });
      var mid = [0, 1, 2].map(function (c) { return on.reduce(function (s, p) { return s + p[c]; }, 0) / on.length; });
      var x = [0, 1, 2].map(function (c) { return on[0][c] - mid[c]; }), y = cross(n, x);
      function angle(p) { var q = p.map(function (z, c) { return z - mid[c]; }); return Math.atan2(dot(q, y), dot(q, x)); }
      return { n: n, small: f.small, on: on.sort(function (p, q) { return angle(p) - angle(q); }) };
    });
  }
  var BODY = { 1: build(1), "-1": build(-1) };

  function smalls(m, turn, tilt) { return BODY[m].filter(function (f) { return f.small; }).map(function (f) { return S.view(f.n, turn, tilt); }); }
  var FIXED = smalls(1, TURN, TILT);
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + part + "%, var(--paper, #ffffff))"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var now = smalls(-1, v.turn, v.tilt), worst = 0;
      FIXED.forEach(function (p) {
        var near = Math.min.apply(null, now.map(function (q) { return Math.acos(Math.max(-1, Math.min(1, dot(p, q)))) * 180 / Math.PI; }));
        worst = Math.max(worst, near);
      });
      return { seen: now.filter(function (q) { return q[2] > 1e-6; }).length, off: worst, say: worst < 25 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      [[-1, v.turn, v.tilt, 110], [1, TURN, TILT, 330]].forEach(function (d) {
        BODY[d[0]].forEach(function (f) {
          var e = S.view(f.n, d[1], d[2]);
          if (e[2] <= 1e-6) return;
          var light = Math.max(0, Math.min(1, -0.35 * e[0] + 0.6 * e[1] + 0.72 * e[2]));
          var pts = f.on.map(function (p) { var q = S.view(p, d[1], d[2]); return t.f2(d[3] + 58 * q[0]) + "," + t.f2(112 - 58 * q[1]); }).join(" ");
          out.push('<polygon class="line" points="' + pts + '" stroke-width="1.2" stroke-linejoin="round" style="' + (f.small ? ink("fill", HAND[d[0]], 75) : ink("fill", "#5A6470", Math.round(34 - 26 * light))) + '"/>');
        });
      });
      out.push('<text class="lab" x="110" y="240" text-anchor="middle" style="font-size:14px">' + (vi ? "tinh thể bạn xoay" : "the one that you turn") + "</text>");
      out.push('<text class="lab" x="330" y="240" text-anchor="middle" style="font-size:14px">' + (vi ? "tinh thể đứng yên" : "the one that stands still") + "</text>");
      return out.join("");
    },
  };
})());
