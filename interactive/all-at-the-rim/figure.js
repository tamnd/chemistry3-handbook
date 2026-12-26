/* O2, chapter 13: β-glucose from all sides, with the places of structures/beta-d-glucose.yaml and the middle plane of the ring level. The still twin is
   figs/O2/o2-13-all-at-the-rim.py. */
chbFigure("all-at-the-rim", (function () {
  var S = chbSpace, W = 420, H = 270, MARKS = [[], [7, 8, 9, 10, 0], [18, 17, 16, 15, 14]], COLOURS = ["", "#0F6868", "#B45309"];
  var MOL = { atoms: [["C", -1.818, 0.275, -2.161], ["C", -0.591, -0.207, -1.373], ["C", -0.65, 0.269, 0.089], ["C", 0.606, -0.192, 0.83], ["C", 1.856, 0.263, 0.082], ["C", 1.777,
        -0.202, -1.381], ["O", 0.599, 0.279, -2.012], ["O", 2.9, 0.333, -2.068], ["O", 3.017, -0.267, 0.739], ["O", 0.589, 0.346, 2.161], ["O", -1.813, -0.238, 0.754], ["O",
        -3.017, -0.346, -1.709], ["H", -1.931, 1.362, -2.083], ["H", -1.698, 0.045, -3.224], ["H", -0.593, -1.307, -1.4], ["H", -0.711, 1.364, 0.129], ["H", 0.602, -1.283,
        0.952], ["H", 1.943, 1.356, 0.135], ["H", 1.835, -1.294, -1.454], ["H", 2.789, 0.036, -2.988], ["H", 3.767, -0.029, 0.157], ["H", 1.487, 0.18, 2.515], ["H", -1.656,
        -0.056, 1.706], ["H", -2.994, -0.333, -0.727]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [5, 7, 1], [4, 8, 1], [3, 9, 1], [2, 10, 1], [0, 11, 1], [0, 12, 1], [0, 13, 1],
        [1, 14, 1], [2, 15, 1], [3, 16, 1], [4, 17, 1], [5, 18, 1], [7, 19, 1], [8, 20, 1], [9, 21, 1], [10, 22, 1], [11, 23, 1]] };

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var open = 100 * Math.abs(Math.sin(v.tilt * Math.PI / 180));
      return { open: open, marked: MARKS[v.mark].length, say: v.mark === 1 ? "large" : v.mark === 2 ? "small" : open < 10 ? "edge" : open > 90 ? "face" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 210, cy: 135, scale: 28 }, out = S.molecule(MOL, o, t.f2);
      var rings = MARKS[v.mark].map(function (i) {
        var a = MOL.atoms[i], p = S.place([a[1], a[2], a[3]], o);
        return '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2((a[0] === "H" ? 0.34 : 0.45) * o.scale * p.f) + '" fill="none" stroke-width="3" style="stroke:color-mix(in srgb, ' +
          COLOURS[v.mark] + ' 80%, var(--ink, #1a1a1a))"/>';
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + rings.join("");
    },
  };
})());
