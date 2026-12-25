/* E2, chapter 10: methylmercury on the sulfur of cysteine, to turn. The places are those of structures/methylmercury-cysteine.yaml, turned so that the long
   axis lies level. In angstroms. Mercury has no colour in space.js, so this figure draws its own balls. */
chbFigure("methylmercury-turn", (function () {
  var S = chbSpace, W = 440, H = 270, SCALE = 40;
  var FILL = { H: ["#FFFFFF", "#1F2328"], C: ["#43474D", "#FFFFFF"], N: ["#0353C9", "#FFFFFF"], O: ["#C30503", "#FFFFFF"], S: ["#F9E370", "#1F2328"], Hg: ["#CBD2DA", "#1F2328"] };
  var ATOMS = [
    ["N", 2.867, 1.768, 0.398], ["C", 2.438, 0.540, -0.330], ["C", 0.959, 0.213, -0.082],
    ["S", -0.145, 1.557, -0.630], ["Hg", -2.299, 0.764, -0.124], ["C", -4.223, 0.055, 0.329],
    ["C", 3.296, -0.662, 0.086], ["O", 2.983, -1.839, 0.027], ["O", 4.528, -0.310, 0.523],
    ["H", 2.736, 1.617, 1.400], ["H", 3.883, 1.839, 0.286], ["H", 2.619, 0.698, -1.400],
    ["H", 0.778, 0.036, 0.984], ["H", 0.666, -0.699, -0.614], ["H", -4.964, 0.799, 0.034],
    ["H", -4.406, -0.873, -0.213], ["H", -4.301, -0.128, 1.400], ["H", 4.964, -1.167, 0.718]];
  // the bonds: two atoms, and one or two lines
  var BONDS = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [1, 6, 1], [6, 7, 2], [6, 8, 1], [0, 9, 1], [0, 10, 1], [1, 11, 1], [2, 12, 1], [2, 13, 1], [5, 14, 1],
    [5, 15, 1], [5, 16, 1], [8, 17, 1]];

  function size(symbol) { return symbol === "H" ? 0.25 : 0.36; }
  function far(i, j) { return Math.hypot(ATOMS[i][1] - ATOMS[j][1], ATOMS[i][2] - ATOMS[j][2], ATOMS[i][3] - ATOMS[j][3]); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var side = Math.abs(Math.cos(v.turn * Math.PI / 180));
      return { carbon: 100 * far(4, 5), sulfur: 100 * far(3, 4), say: side < 0.35 ? "end" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, out = [];
      // smaller when the long axis points up, so that every ball stays inside
      o.scale *= ATOMS.reduce(function (s, a) {
        var p = S.place([a[1], a[2], a[3]], o), r = o.scale * p.f * size(a[0]) + 3;
        return Math.min(s, W / 2 / (Math.abs(p.x - o.cx) + r), H / 2 / (Math.abs(p.y - o.cy) + r));
      }, 1);
      var at = ATOMS.map(function (a) { return S.place([a[1], a[2], a[3]], o); });
      BONDS.forEach(function (b) {
        var p = ATOMS[b[0]], q = ATOMS[b[1]], d = far(b[0], b[1]), n = b[2], k;
        var ends = [size(p[0]) / d, 1 - size(q[0]) / d].map(function (s) { return S.place([1, 2, 3].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); });
        var dx = ends[1].x - ends[0].x, dy = ends[1].y - ends[0].y, long = Math.hypot(dx, dy) || 1;
        for (k = 0; k < n; k++) {
          var s = (2 * k - n + 1) * 0.09 * o.scale / long;
          out.push({ z: (at[b[0]].z + at[b[1]].z) / 2, svg: '<line class="stick" x1="' + t.f2(ends[0].x - s * dy) + '" y1="' + t.f2(ends[0].y + s * dx) + '" x2="' + t.f2(ends[1].x - s * dy) + '" y2="' + t.f2(ends[1].y + s * dx) + '"/>' });
        }
      });
      ATOMS.forEach(function (a, i) {
        var c = FILL[a[0]], r = o.scale * at[i].f * size(a[0]);
        out.push({ z: at[i].z, svg: '<circle class="atom" cx="' + t.f2(at[i].x) + '" cy="' + t.f2(at[i].y) + '" r="' + t.f2(r) + '" fill="' + c[0] + '"/>' +
          '<text class="symbol" x="' + t.f2(at[i].x) + '" y="' + t.f2(at[i].y + 0.38 * r) + '" font-size="' + t.f2(1.05 * r) + '" fill="' + c[1] + '" text-anchor="middle">' + a[0] + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
