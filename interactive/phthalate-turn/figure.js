/* A1, chapter 3: the hydrogen phthalate ion that turns, with its acid proton marked. The places are those of structures/hydrogen-phthalate.yaml,
   drawn from usual lengths and angles and not measured. */
chbFigure("phthalate-turn", (function () {
  var S = chbSpace, W = 420, H = 270, SCALE = 25, ACID = 12;
  var ION = { atoms: [["O", -2.527, 1.338, 0.534], ["C", -1.353, 1.531, -0.037], ["O", -0.997, 2.585, -0.513], ["C", -0.498, 0.311, -0.037], ["C", -1.193, -0.893, -0.037],
      ["C", -0.498, -2.097, -0.037], ["C", 0.892, -2.097, -0.037], ["C", 1.587, -0.893, -0.037], ["C", 0.892, 0.311, -0.037], ["C", 1.752, 1.54,
      -0.037], ["O", 1.809, 2.216, 1.013], ["O", 2.368, 1.825, -1.086], ["H", -3.021, 2.173, 0.494], ["H", -2.273, -0.893, -0.037], ["H", -1.038,
      -3.032, -0.037], ["H", 1.432, -3.032, -0.037], ["H", 2.667, -0.893, -0.037]],
    bonds: [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 2], [4, 5, 1], [5, 6, 2], [6, 7, 1], [7, 8, 2], [8, 3, 1], [8, 9, 1], [9, 10, 1], [9, 11, 2], [0, 12, 1], [4,
      13, 1], [5, 14, 1], [6, 15, 1], [7, 16, 1]] };

  // How far the line of sight is out of the flat side of the ring, in degrees: 0 on the edge, 90 on the face.
  function face(v) {
    var n = S.view([0, 0, 1], v.turn, v.tilt);
    return Math.asin(Math.min(1, Math.abs(n[2]))) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var f = face(v);
      return { face: f, say: f < 15 ? "edge" : f > 65 ? "front" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, a = ION.atoms[ACID], p = S.place([a[1], a[2], a[3]], o);
      var side = p.x < W / 2 ? -1 : 1;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(ION, o, t.f2)) +
        '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="12" fill="none" stroke="#1D4ED8" stroke-width="2"/>' +
        '<text class="lab" x="' + t.f2(p.x + 17 * side) + '" y="' + t.f2(p.y + 5) + '" text-anchor="' + (side < 0 ? "end" : "start") + '" style="font-weight:700">H</text>';
    },
  };
})());
