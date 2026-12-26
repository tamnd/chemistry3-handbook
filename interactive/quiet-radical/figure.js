/* O1, chapter 12: the place of the single electron in two radicals, to turn. The places are those of the records ethoxyl-radical and
   4-methoxyphenoxyl-radical, calculated shapes with all heavy atoms in the sheet z = 0. The shares are the squares of the numbers of one
   orbital after Hueckel (outer O: h = 1, k = 1; inner O: h = 2, k = 0.8). The still twin is figs/O1/o1-12-quiet-radical.py. */
chbFigure("quiet-radical", (function () {
  var S = chbSpace, W = 420, H = 260, SCALE = [33, 36];
  var M = [
    { name: { en: "a radical of the kind RO", vi: "một gốc kiểu RO" }, spot: 2,
      share: { 2: 1 },
      atoms: [["C", 1.206, -0.24, 0], ["C", -0.109, 0.56, 0], ["O", -1.097, -0.32, 0], ["H", 1.298, -0.876, 0.889], ["H", 2.059, 0.448, 0],
        ["H", 1.298, -0.876, -0.889], ["H", -0.024, 1.253, 0.852], ["H", -0.024, 1.253, -0.852]],
      bonds: [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [1, 7, 1]] },
    { name: { en: "the ring part of vitamin E", vi: "phần vòng của vitamin E" }, spot: 6,
      share: { 1: 0.0486, 2: 0.1887, 3: 0.0325, 4: 0.1282, 5: 0.1101, 6: 0.3313, 7: 0.1282, 8: 0.0325 },
      atoms: [["C", 3.225, 0.598, 0], ["O", 2.342, -0.515, 0], ["C", 1.004, -0.224, 0], ["C", 0.156, -1.325, 0], ["C", -1.237, -1.151, 0],
        ["C", -1.854, 0.112, 0], ["O", -3.119, 0.263, 0], ["C", -0.958, 1.195, 0], ["C", 0.439, 1.046, 0], ["H", 4.249, 0.212, 0],
        ["H", 3.1, 1.204, -0.904], ["H", 3.1, 1.204, 0.904], ["H", 0.564, -2.33, 0], ["H", -1.873, -2.035, 0], ["H", -1.375, 2.202, 0],
        ["H", 1.036, 1.948, 0]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 2], [5, 6, 1], [5, 7, 1], [7, 8, 2], [8, 2, 1], [0, 9, 1], [0, 10, 1], [0, 11, 1],
        [3, 12, 1], [4, 13, 1], [7, 14, 1], [8, 15, 1]] }
  ];

  /* one ball of the cloud: its radius grows with the root of the share, and it touches the sheet of the atoms */
  function ball(place, share, side, o, f2) {
    var r = 1.645 * Math.sqrt(share), q = S.place([place[0], place[1], side * (r + 0.1)], o);
    return { z: 100 * q.z, svg: '<circle cx="' + f2(q.x) + '" cy="' + f2(q.y) + '" r="' + f2(r * o.scale * q.f) +
      '" fill="#0F766E" fill-opacity="0.3" stroke="#0F766E" stroke-width="1"/>' };
  }

  // Moves the picture, and makes it smaller when that is not enough, so that every ball stays inside. pts has [x, y, z, radius]; box has the left, right, upper and lower border.
  function fit(pts, o, box) {
    var q = pts.map(function (a) { var p = S.place(a, o), r = o.scale * p.f * a[3]; return [p.x - o.cx - r, p.y - o.cy - r, p.x - o.cx + r, p.y - o.cy + r]; });
    function end(k) { return (k < 2 ? Math.min : Math.max).apply(null, q.map(function (b) { return b[k]; })); }
    var s = Math.min(1, (box[1] - box[0]) / (end(2) - end(0)), (box[3] - box[2]) / (end(3) - end(1)));
    o.scale *= s;
    o.cx = Math.min(Math.max(o.cx, box[0] - s * end(0)), box[1] - s * end(2));
    o.cy = Math.min(Math.max(o.cy, box[2] - s * end(1)), box[3] - s * end(3));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var one = M[v.show - 1], here = 100 * one.share[one.spot], up = Math.abs(v.tilt), n = 0, k;
      for (k in one.share) n++;
      return { here: here, away: 100 - here, atoms: n, say: v.show === 1 ? "single" : up >= 60 ? "edge" : up <= 15 ? "above" : "spread" };
    },
    draw: function (v, m, t) {
      var one = M[v.show - 1], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 120, scale: SCALE[v.show - 1] }, more = [], k;
      fit(one.atoms.map(function (a) { return a.slice(1).concat(0.36); }), o, [2, W - 2, 2, 226]);
      for (k in one.share) more.push(ball(one.atoms[k].slice(1), one.share[k], 1, o, t.f2), ball(one.atoms[k].slice(1), one.share[k], -1, o, t.f2));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(one, o, t.f2).concat(more)) +
        '<text class="lab" x="' + W / 2 + '" y="' + (H - 6) + '" text-anchor="middle">' + one.name[t.lang === "vi" ? "vi" : "en"] + "</text>";
    },
  };
})());
