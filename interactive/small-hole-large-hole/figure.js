/* M2, Chapter 4: a small hole and a large hole between two layers of balls; see figure.yaml. The unit is the distance of two balls that touch. */
chbFigure("small-hole-large-hole", (function () {
  var S = chbSpace, W = 440, H = 330, h = Math.sqrt(2 / 3), s3 = Math.sqrt(3);
  var LOW = [], UP = [];
  [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [0, 2]].forEach(function (p) { LOW.push([p[0] + p[1] / 2, p[1] * s3 / 2, 0]); });
  [[0, 0], [1, 0], [0, 1]].forEach(function (p) { UP.push([p[0] + p[1] / 2 + 0.5, p[1] * s3 / 2 + 1 / (2 * s3), h]); });
  // The small hole lies under the first ball of the upper layer, the large one over the middle of the three lower balls that the upper three do not cover.
  var HOLES = { 1: { p: [0.5, 1 / (2 * s3), h / 4], near: Math.sqrt(6) / 4, say: "small" }, 2: { p: [1, 1 / s3, h / 2], near: Math.sqrt(2) / 2, say: "large" } };
  function dist(a, b) { return Math.sqrt(Math.pow(a[0] - b[0], 2) + Math.pow(a[1] - b[1], 2) + Math.pow(a[2] - b[2], 2)); }
  function at(p) { return [p[0] - 1, p[2] - h / 2, -(p[1] - 1 / s3)]; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var hole = HOLES[v.which], n = LOW.concat(UP).filter(function (q) { return dist(q, hole.p) < hole.near + 1e-6; }).length;
      return { balls: n, room: 2 * hole.near - 1, say: v.lift > 0 ? "lifted" : hole.say };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 165, scale: 92 }, hole = HOLES[v.which], out = [], c = v.which === 1 ? "#B45309" : "#0F6868";
      var g = S.place(at([hole.p[0], hole.p[1], hole.p[2] + (hole.p[2] > h / 3 ? v.lift / 2 : 0)]), o);
      function ball(q, up) {
        var near = dist(q, hole.p) < hole.near + 1e-6, p = S.place(at([q[0], q[1], q[2] + (up ? v.lift : 0)]), o);
        out.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(24 * p.f) + '" fill="' + (up ? "#C4B5FD" : "#93C5FD") + '" stroke="' + (near ? c : "#475569") + '" stroke-width="' + (near ? 4 : 1) + '"/>' });
        if (near) out.push({ z: (p.z + g.z) / 2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(g.x) + '" y2="' + t.f2(g.y) + '" stroke="' + c + '" stroke-width="2.5"/>' });
      }
      LOW.forEach(function (q) { ball(q, false); });
      UP.forEach(function (q) { ball(q, true); });
      out.push({ z: g.z, svg: '<circle cx="' + t.f2(g.x) + '" cy="' + t.f2(g.y) + '" r="' + t.f2(48 * m.room * g.f) + '" fill="' + c + '" stroke="#FFFFFF"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
