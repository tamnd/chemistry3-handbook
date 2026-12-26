/* I1, chapter 12: xenon difluoride with its three lone pairs, to turn. See figure.yaml. */
chbFigure("xef2-line", (function () {
  var S = chbSpace, W = 420, H = 260, LONG = 1.97, MOLECULE = { atoms: [["Xe", 0, 0, 0], ["F", LONG, 0, 0], ["F", -LONG, 0, 0]], bonds: [[0, 1, 1], [0, 2, 1]] };
  var BELT = [90, 210, 330].map(function (a) { return [0, Math.sin(a * Math.PI / 180), Math.cos(a * Math.PI / 180)]; });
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
      var p = S.view([1, 0, 0], v.turn, v.tilt), share = Math.hypot(p[0], p[1]);
      return { seen: 200 * LONG * share, angle: 180, say: share > 0.85 ? "side" : share < 0.3 ? "end" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 66 };
      fit(MOLECULE.atoms.map(function (a) { return a.slice(1).concat(0.36); }).concat(BELT.map(function (d) { return [0, 1.09 * d[1], 1.09 * d[2], 0.36]; })), o, [2, W - 2, 2, H - 2]);
      var parts = S.molecule(MOLECULE, o, t.f2).concat(BELT.map(function (d) { return S.lobe([0.3 * d[0], 0.3 * d[1], 0.3 * d[2]], d, o, t.f2, 2); }));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
