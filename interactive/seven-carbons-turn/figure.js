/* O3, chapter 14: the cage of seven carbon atoms with its numbers, to turn; see figure.yaml. */
chbFigure("seven-carbons-turn", (function () {
  var S = chbSpace, W = 320, H = 250;
  var AT = [[0, 0, 1.13], [1.25, -0.83, 0.78], [1.25, -0.83, -0.78], [0, 0, -1.13], [-1.25, -0.83, -0.78], [-1.25, -0.83, 0.78], [0, 1.04, 0]];
  var BONDS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 6], [3, 6]];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = S.view([0, 0, 1], v.turn, v.tilt)[2], b = S.view([0, 1, 0], v.turn, v.tilt)[2];
      var away = Math.acos(Math.min(1, Math.abs(a))) * 180 / Math.PI;
      return { away: away, say: b > 0.93 ? "above" : b < -0.93 ? "below" : Math.abs(a) > 0.93 ? "front" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 160, cy: 125, scale: 54 }, pieces = [];
      var p = AT.map(function (a) { return S.place(a, o); });
      BONDS.forEach(function (b) {
        var u = AT[b[0]], w = AT[b[1]], d = 0.2 / Math.hypot(u[0] - w[0], u[1] - w[1], u[2] - w[2]);
        var ends = [d, 1 - d].map(function (s) { return S.place([0, 1, 2].map(function (k) { return u[k] + s * (w[k] - u[k]); }), o); });
        var a = ends[0], c = ends[1];
        pieces.push({ z: (a.z + c.z) / 2, svg: '<line class="stick" style="stroke-width:3" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(c.x) + '" y2="' + t.f2(c.y) + '"/>' });
      });
      p.forEach(function (a, i) {
        var hot = i === 0 || i === 3 || i === 6, r = 10.5 * a.f;
        pieces.push({ z: a.z + 0.02, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + (hot ? "#0F6868" : "#43474D") + '"/>' +
          '<text class="symbol" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.36 * 1.25 * r) + '" font-size="' + t.f2(1.25 * r) + '" fill="#FFFFFF" text-anchor="middle">' + (i + 1) + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
