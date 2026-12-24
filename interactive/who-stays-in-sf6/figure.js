/* F7, chapter 8: sulfur hexafluoride under one move of each of its ten classes, with rings at the atoms that stay; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("who-stays-in-sf6", (function () {
  var S = chbSpace, W = 440, H = 300, AT = [[0.0, 0.0, 0.0], [1.561, 0.0, 0.0], [-1.561, 0.0, 0.0], [0.0, 1.561, 0.0], [0.0, -1.561, 0.0], [0.0, 0.0, 1.561], [0.0, 0.0, -1.561]];
  // one move of each class: its axis, its angle, and 1 for a turn or -1 when the axis is turned over as well
  var MOVES = [[[0, 0, 1], 0, 1], [[-0.57735, -0.57735, 0.57735], 120, 1], [[0.707107, 0.0, -0.707107], 180, 1], [[0.0, 0.0, 1.0], 90, 1], [[0.0, 0.0, 1.0], 180, 1], [[0, 0, 1], 180, -1], [[0.57735, -0.57735, 0.57735], 60, -1], [[0.707107, -0.707107, 0.0], 0, -1], [[0.0, 1.0, 0.0], -90, -1], [[0.0, 1.0, 0.0], 0, -1]];
  var NAMES = ["E", "8C<tspan dy='4' style='font-size:75%'>3</tspan><tspan dy='-4'>​</tspan>", "6C<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>′", "6C<tspan dy='4' style='font-size:75%'>4</tspan><tspan dy='-4'>​</tspan>", "3C<tspan dy='4' style='font-size:75%'>2</tspan><tspan dy='-4'>​</tspan>", "i", "8S<tspan dy='4' style='font-size:75%'>6</tspan><tspan dy='-4'>​</tspan>", "6σ<tspan dy='4' style='font-size:75%'>d</tspan><tspan dy='-4'>​</tspan>", "6S<tspan dy='4' style='font-size:75%'>4</tspan><tspan dy='-4'>​</tspan>", "3σ<tspan dy='4' style='font-size:75%'>h</tspan><tspan dy='-4'>​</tspan>"];

  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function room(p) { return [p[1], p[2], p[0]]; }
  function step(p, k, g) {                                      // the part g of the move number k: first the turn, then the way through the mirror
    var u = MOVES[k][0], s = MOVES[k][2], first = s === 1 ? g : MOVES[k][1] === 0 ? 0 : Math.min(1, 2 * g), then = s === 1 ? 0 : MOVES[k][1] === 0 ? g : Math.max(0, 2 * g - 1);
    var a = MOVES[k][1] * first * Math.PI / 180, c = Math.cos(a), n = Math.sin(a), d = u[0] * p[0] + u[1] * p[1] + u[2] * p[2];
    var x = [u[1] * p[2] - u[2] * p[1], u[2] * p[0] - u[0] * p[2], u[0] * p[1] - u[1] * p[0]];
    return p.map(function (q, i) { return q * c + x[i] * n + u[i] * d * (1 - c) - 2 * (Math.abs(then - 0.5) < 0.01 ? 0.49 : then) * d * u[i]; });
  }
  function stays(k) {
    return AT.map(function (p) { var q = step(p, k, 1); return Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) < 1e-3; });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = v.which - 1, n = stays(k).filter(Boolean).length, x = Math.round(2 * Math.cos(MOVES[k][1] * Math.PI / 180) + MOVES[k][2]) + 0;
      return { stay: n, times: x, all: n * x + 0, say: { 7: "same", 1: "none", 3: "three", 5: "five" }[n] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 150, scale: 56 }, k = v.which - 1, u = MOVES[k][0], now = AT.map(function (p) { return step(p, k, v.go / 100); });
      var pieces = S.molecule({ atoms: now.map(function (p, i) { return ["SFFFFFF"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1]] }, o, t.f2);
      if (k && MOVES[k][1] !== 0 && NAMES[k] !== "i") pieces = pieces.concat(seg(room(u.map(function (x) { return -2.1 * x; })), room(u.map(function (x) { return 2.1 * x; })), o, t, 'stroke="' + (MOVES[k][2] === 1 ? "#1D4ED8" : "#0D9488") + '" stroke-width="2"'));
      if (NAMES[k].indexOf("\u03c3") >= 0) {
        var w = Math.abs(u[2]) > 0.9 ? [1, 0, 0] : [-u[1], u[0], 0], L = Math.hypot(w[0], w[1], w[2]) || 1, i, rim = [];
        if (L < 0.5) w = [0, 0, 1];
        w = w.map(function (x) { return x / Math.hypot(w[0], w[1], w[2]); });
        var z = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
        for (i = 0; i < 48; i++) rim.push([0, 1, 2].map(function (j) { return 2 * (Math.cos(i * Math.PI / 24) * w[j] + Math.sin(i * Math.PI / 24) * z[j]); }));
        rim.forEach(function (p, i) { if (i % 2 === 0) pieces = pieces.concat(seg(room(p), room(rim[(i + 1) % 48]), o, t, 'stroke="#B45309" stroke-width="2.2"')); });
      }
      stays(k).forEach(function (yes, i) { if (yes) { var r = ring(room(now[i]), 0.46, o, t, 'fill="none" stroke="#15803D" stroke-width="2.6"'); r.z += 0.1; pieces.push(r); } });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="14" y="26" style="font-size:16px">' + NAMES[k] + "</text>";
    },
  };
})());
