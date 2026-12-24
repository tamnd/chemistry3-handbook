/* F7, chapter 8: ammonia from above under each of its six moves, with rings at the atoms that stay; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("who-stays-in-ammonia", (function () {
  var S = chbSpace, W = 440, H = 300, AT = [[0.0, 0.0, 0.0], [0.9373, 0.0, -0.3815], [-0.4687, 0.8118, -0.3815], [-0.4687, -0.8118, -0.3815]];

  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function word(p, text, o, t, dx, dy) {
    var a = S.place(p, o);
    return { z: a.z + 0.6, svg: '<text class="lab" x="' + t.f2(a.x + dx) + '" y="' + t.f2(a.y + dy) + '" text-anchor="middle">' + text + "</text>" };
  }
  function room(p) { return [p[1], p[2], p[0]]; }
  function step(p, v) {                                         // the move done by v.go percent: a turn by a part of its angle, a mirror as a way through its line
    var g = v.go / 100, a;
    if (v.move < 4) { a = (v.move - 1) * 120 * g * Math.PI / 180; return [p[0] * Math.cos(a) - p[1] * Math.sin(a), p[0] * Math.sin(a) + p[1] * Math.cos(a), p[2]]; }
    a = (v.move - 4) * 120 * Math.PI / 180;
    var n = [-Math.sin(a), Math.cos(a)], d = 2 * g * (p[0] * n[0] + p[1] * n[1]);
    return [p[0] - d * n[0], p[1] - d * n[1], p[2]];
  }
  function stays(v) {
    var full = { move: v.move, go: 100 };
    return AT.map(function (p) { var q = step(p, full); return Math.hypot(q[0] - p[0], q[1] - p[1]) < 1e-3; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = stays(v).filter(Boolean).length, k = v.move === 1 ? 3 : v.move < 4 ? 0 : 1;
      return { stay: n, times: k, all: n * k, say: v.move === 1 ? "same" : v.move < 4 ? "turned" : "mirror" };
    },
    draw: function (v, m, t) {
      var o = { turn: 90, tilt: 90, cx: 220, cy: 150, scale: 90 }, now = AT.map(function (p) { return step(p, v); }), pieces = S.molecule({ atoms: now.map(function (p, i) { return ["NHHH"[i]].concat(room(p)); }), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }, o, t.f2);
      stays(v).forEach(function (yes, i) {
        if (yes) { var r = ring(room(now[i]), i ? 0.33 : 0.44, o, t, 'fill="none" stroke="#15803D" stroke-width="3"'); r.z += 0.2; pieces.push(r); }
        if (i) { pieces.push(ring(room(AT[i]), 0.27, o, t, 'fill="none" stroke="#94A3B8" stroke-dasharray="4 4"')); pieces.push(word(room([1.36 * now[i][0] - 0.3 * now[i][1], 1.36 * now[i][1] + 0.3 * now[i][0], now[i][2]]), String(i), o, t, 0, 5)); }
      });
      if (v.move > 3) {
        var a = (v.move - 4) * 120 * Math.PI / 180, x = Math.cos(a), y = Math.sin(a);
        pieces.unshift({ z: -9, svg: '<line x1="' + t.f2(220 - 136 * x) + '" y1="' + t.f2(150 + 136 * y) + '" x2="' + t.f2(220 + 136 * x) + '" y2="' + t.f2(150 - 136 * y) + '" stroke="#B45309" stroke-width="2" stroke-dasharray="8 5"/>' });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
