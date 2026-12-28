/* I3, chapter 7: Vaska's complex from a crystal, COD record 4123289 (public domain), to turn. Iridium stands at zero and the square lies flat: chlorine to
   the right, the phosphorus atoms to the front and to the back. Without hydrogen atoms, places in angstroms. See figure.yaml. */
chbFigure("vaska-in-space", (function () {
  var S = chbSpace, W = 440, H = 340, METAL = ["#CBD2DA", "#1F2328"], R = 0.55;
  var NEAR = [["P", 0.087, 0, 2.304], ["Cl", 2.367, 0, 0], ["P", -0.048, 0.027, -2.338], ["C", -1.748, 0.049, 0.006], ["O", -2.871, 0.055, -0.015]];
  var NEARBONDS = [[3, 4, 2]];
  var RINGS = [["P", 0.087, 0, 2.304], ["P", -0.048, 0.027, -2.338], ["C", 1.313, -1.151, 2.994], ["C", 0.07, 1.901, 4.371], ["C", 0.396, 1.599, 3.065],
    ["C", -1.362, 1.128, -3.001], ["C", -1.494, -0.477, 3.183], ["C", 1.015, 2.569, 2.264], ["C", -0.47, -1.662, -2.973], ["C", -0.23, -2.025, -4.312],
    ["C", -0.995, -2.603, -2.129], ["C", -3.98, -1.152, 4.245], ["C", -0.525, -3.32, -4.74], ["C", 1.425, 0.562, -3.191], ["C", 1.44, -2.417, 2.425],
    ["C", 2.55, -0.241, -3.251], ["C", -2.05, 0.832, -4.177], ["C", -1.644, 2.296, -2.29], ["C", 0.967, 4.105, 4.131], ["C", -1.275, -3.886, -2.542],
    ["C", -1.664, -1.707, 3.824], ["C", -2.973, 1.733, -4.691], ["C", 0.377, 3.142, 4.902], ["C", 1.488, 1.831, -3.769], ["C", -1.053, -4.251, -3.849],
    ["C", -3.157, 2.944, -4.063], ["C", 1.295, 3.826, 2.809], ["C", -3.814, 0.068, 3.597], ["C", 2.373, -3.32, 2.884], ["C", -2.937, -2.047, 4.319],
    ["C", -2.573, 3.201, -2.8], ["C", 2.109, -0.836, 4.098], ["C", 3.255, -2.957, 3.887], ["C", -2.579, 0.387, 3.072], ["C", 3.08, -1.744, 4.529],
    ["C", 2.649, 2.236, -4.417], ["C", 3.754, 1.44, -4.463], ["C", 3.715, 0.19, -3.867]];
  var RINGBONDS = [[0, 2, 1], [0, 4, 1], [0, 6, 1], [1, 5, 1], [1, 8, 1], [1, 13, 1], [2, 14, 1], [2, 31, 1], [3, 4, 1], [3, 22, 1], [4, 7, 1], [5, 16, 1], [5, 17, 1],
    [6, 20, 1], [6, 33, 1], [7, 26, 1], [8, 9, 1], [8, 10, 1], [9, 12, 1], [10, 19, 1], [11, 27, 1], [11, 29, 1], [12, 24, 1], [13, 15, 1], [13, 23, 1],
    [14, 28, 1], [15, 37, 1], [16, 21, 1], [17, 30, 1], [18, 22, 1], [18, 26, 1], [19, 24, 1], [20, 29, 1], [21, 25, 1], [23, 35, 1], [25, 30, 1],
    [27, 33, 1], [28, 32, 1], [31, 34, 1], [32, 34, 1], [35, 36, 1], [36, 37, 1]];
  var TO = [0, 1, 2, 3];                                          // the four atoms of NEAR that iridium holds

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = 90 - Math.abs(v.tilt);                             // the normal of the square is y, and a turn leaves it where it is
      return { angle: a, say: a <= 25 ? "above" : a >= 75 ? "edge" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 21 }, g = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 21, ghost: true };
      var out = S.molecule({ atoms: RINGS, bonds: RINGBONDS }, g, t.f2).concat(S.molecule({ atoms: NEAR, bonds: NEARBONDS }, o, t.f2));
      TO.forEach(function (k) {
        var q = NEAR[k].slice(1), d = Math.hypot(q[0], q[1], q[2]);
        var e = [R / d, 1 - 0.36 / d].map(function (s) { return S.place([s * q[0], s * q[1], s * q[2]], o); });
        out.push({ z: S.place(q, o).z / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) +
          '" style="stroke-width:4"/>' });
      });
      var r = R * o.scale;
      out.push({ z: 0, svg: '<circle class="atom" cx="' + W / 2 + '" cy="' + H / 2 + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + W / 2 + '" y="' +
        t.f2(H / 2 + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="' + METAL[1] + '" text-anchor="middle">Ir</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
