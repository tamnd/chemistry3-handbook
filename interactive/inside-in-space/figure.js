/* B1, chapter 1: a cube of 30 nm of the inside of a bacterium, to turn. The places are in nm from the middle of the cube. See figure.yaml. */
chbFigure("inside-in-space", (function () {
  var S = chbSpace, W = 420, H = 312, WIDE = 4.243222, HALF = 15;
  var AT = [
    [-6.8, -1.8, -10.5], [2.4, 7.3, 9.4], [-4.5, -10, -2.6], [2.4, -6.4, 3.7], [10.3, -2.8, -0.5], [6.9, 2.8, 6.3], [0.2, 9.8, -8.8],
    [2.5, -10.4, 11.9], [-1.7, -9.7, 10.3], [11, -6.8, -4.6], [-8.1, -2.8, -0.6], [-5.3, -4.4, -6.1], [-9.9, -8.9, 12.4], [-8.3, 8.4, 10.3],
    [3.4, 4.5, -5.2], [-8.7, 11.6, -6.1], [11.3, 7.7, 10.2], [-2.8, -2.2, -1.5], [3.6, -6.7, -1.1], [1.5, -4.3, 7.5], [12.8, 11.8, -1.1],
    [-3.5, 3.4, -1.6], [11.4, -2.3, 9.3], [-2.9, 2.1, 4.2], [12.6, -5.2, 3.7], [-8.4, 2, 0.7], [8.6, 1.4, -2.9], [-4.4, 8.4, 8.5],
    [7.2, 9.9, 2.5], [12.1, 2.7, 10.9], [-12, -4.1, -3.3], [10.3, -11.7, -11.6], [11.8, -7.7, -12.4], [10.5, 10.4, -11.6], [-2, 3.8, -12.3],
    [1.6, -4.8, -5.4], [-9.7, 2.1, -7.9], [6.9, 9.8, -5.8], [-10.1, -10.4, 7.1], [-1.6, -11.5, 0.3], [-9, -7.3, 4.3], [9.5, -8.8, 0.7],
    [-11.8, 12.7, 0.9], [4.4, -9.9, -6.1], [0.8, -4, -12.3], [10.5, 3.9, 3.7], [6.3, 0.1, -8.3], [-5.1, -12.5, 7.6], [-8.5, -9.7, -12.5],
    [0.6, 4.8, 12.4], [-9, -1.3, 7.7], [-11.5, -11.4, 0.6], [9.6, -0.3, 4.9], [-10.2, 7.5, 1.2], [-11.8, 7, 6], [4.2, -10.3, 2.2],
    [-5.1, -3.6, 7.7], [1.6, 0.5, 1.8], [-9.3, 1, 11.6], [9.9, -11.7, 6.2], [-1.2, -12.5, -11.8], [-5.9, 12.2, -0.3], [-0.3, 5.2, 2.1],
    [12.1, -2.1, -11.7], [6.1, 11.6, 10], [7, -8.4, -9.2], [-3.2, 12.2, 5.3], [-11.7, 10.1, -11], [11.6, -7.3, 12.5], [8.3, -12.8, -6.2],
    [0, 10.9, -1.3], [7.4, 6.3, -11], [-5.1, 2, 11.9], [12.1, 12.2, 4.8], [6.9, -0.1, 9.6], [-11.4, 3, -3.5], [2.7, 0.3, -4],
    [5.5, 6.9, -1.8], [-11.5, 11.5, 5.8], [-9.2, 6.5, -4.8], [-2.2, -4.1, 12.1], [-6.7, 5.4, -8.4], [-9.9, -8, -5.1], [-1.5, 4.5, -5.4],
    [11.2, 5.4, -1.6], [7.1, 4.4, 11.3], [-3.8, 9.5, -3.7], [-5.8, -12.5, 1.6], [7.1, 7.3, 6.6], [-12.2, -10.7, -8]
  ];
  function tint(k) { return "rgb(" + [15, 118, 110].map(function (c) { return Math.round(255 - k * (255 - c)); }).join(",") + ")"; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var at = AT.map(function (p) { return S.view(p, v.turn, v.tilt); });
      var sight = at.filter(function (p) {
        return !at.some(function (q) { return q[2] > p[2] && Math.hypot(p[0] - q[0], p[1] - q[1]) < WIDE; });
      }).length;
      return { sight: sight, full: 100 * AT.length * Math.PI / 6 * Math.pow(WIDE, 3) / Math.pow(2 * HALF, 3), say: (v.turn % 90 === 0 && v.tilt % 90 === 0) ? "face" : "slant" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 222, cy: 156, scale: 5.7 }, f2 = t.f2, parts = [], corners = [], far = 0;
      for (var i = 0; i < 8; i++) corners.push(S.place([i & 1 ? HALF : -HALF, i & 2 ? HALF : -HALF, i & 4 ? HALF : -HALF], o, true));
      corners.forEach(function (c, i) { if (c.z < corners[far].z) far = i; });
      for (i = 0; i < 8; i++) [1, 2, 4].forEach(function (b) {
        var k = i | b, p = corners[i], q = corners[k], behind = i === far || k === far;
        if (k !== i) parts.push({ z: behind ? -99 : 99, svg: '<line stroke="' + (behind ? "#9CA3AF" : "#1F2328") + '" stroke-width="' + (behind ? 1 : 1.5) + '" x1="' + f2(p.x) + '" y1="' + f2(p.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '"/>' });
      });
      AT.forEach(function (a) {
        var p = S.place(a, o, true);
        parts.push({ z: p.z, svg: '<circle fill="' + tint(0.5 + 0.018 * p.z) + '" stroke="#0F766E" stroke-width="1" cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="' + f2(WIDE / 2 * o.scale) + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<line class="axis" x1="12" x2="69" y1="284" y2="284"/><line class="axis" x1="12" x2="12" y1="280" y2="288"/><line class="axis" x1="69" x2="69" y1="280" y2="288"/>' +
        '<text class="lab" x="40" y="304" text-anchor="middle">10 nm</text>';
    }
  };
})());
