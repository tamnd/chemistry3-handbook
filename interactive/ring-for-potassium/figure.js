/* A1, chapter 12: the ring 18-crown-6 that turns, with a potassium ion or empty. The places of the atoms are those of
   structures/18-crown-6.yaml, from a crystal; the potassium ion lies at the origin. The empty ring keeps the shape that it has round
   the ion. The still picture is figs/A1/a1-12-ring-for-potassium.py. */
chbFigure("ring-for-potassium", (function () {
  var S = chbSpace, W = 420, H = 290, SCALE = 29, ION = "#B45309";
  var ATOMS = [["C", -2.262, 2.799, -0.374], ["C", -1.053, 3.49, 0.183], ["O", 0.105, 2.768, -0.195],
    ["C", 1.291, 3.354, 0.325], ["C", 2.472, 2.644, -0.262], ["O", 2.485, 1.301, 0.192],
    ["C", 3.532, 0.542, -0.403], ["C", 3.542, -0.823, 0.192], ["O", 2.349, -1.5, -0.194],
    ["C", 2.262, -2.799, 0.374], ["C", 1.053, -3.49, -0.183], ["O", -0.105, -2.768, 0.195],
    ["C", -1.291, -3.354, -0.325], ["C", -2.472, -2.644, 0.262], ["O", -2.485, -1.301, -0.192],
    ["C", -3.532, -0.542, 0.403], ["C", -3.542, 0.823, -0.192], ["O", -2.349, 1.5, 0.194],
    ["H", -3.061, 3.307, -0.162], ["H", -2.191, 2.733, -1.339], ["H", -1.004, 4.395, -0.16],
    ["H", -1.115, 3.534, 1.149], ["H", 1.302, 3.272, 1.292], ["H", 1.322, 4.296, 0.097],
    ["H", 2.419, 2.663, -1.231], ["H", 3.29, 3.091, 0.006], ["H", 4.385, 0.976, -0.244],
    ["H", 3.395, 0.483, -1.36], ["H", 4.317, -1.314, -0.123], ["H", 3.59, -0.763, 1.158],
    ["H", 3.061, -3.307, 0.162], ["H", 2.191, -2.733, 1.339], ["H", 1.004, -4.395, 0.16],
    ["H", 1.115, -3.534, -1.149], ["H", -1.302, -3.272, -1.292], ["H", -1.322, -4.296, -0.097],
    ["H", -2.419, -2.663, 1.231], ["H", -3.29, -3.091, -0.006], ["H", -4.385, -0.976, 0.244],
    ["H", -3.395, -0.483, 1.36], ["H", -4.317, 1.314, 0.123], ["H", -3.59, 0.763, -1.158]];
  var BONDS = [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1],
    [9, 10, 1], [10, 11, 1], [11, 12, 1], [12, 13, 1], [13, 14, 1], [14, 15, 1], [15, 16, 1], [16, 17, 1], [17, 0, 1],
    [0, 18, 1], [0, 19, 1], [1, 20, 1], [1, 21, 1], [3, 22, 1], [3, 23, 1], [4, 24, 1], [4, 25, 1], [6, 26, 1],
    [6, 27, 1], [7, 28, 1], [7, 29, 1], [9, 30, 1], [9, 31, 1], [10, 32, 1], [10, 33, 1], [12, 34, 1], [12, 35, 1],
    [13, 36, 1], [13, 37, 1], [15, 38, 1], [15, 39, 1], [16, 40, 1], [16, 41, 1]];
  var RING = ATOMS.filter(function (a) { return a[0] === "O"; });

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var far = RING.map(function (a) { return Math.hypot(a[1], a[2], a[3]); });
      return { near: Math.min.apply(null, far), far: Math.max.apply(null, far), z: v.guest, say: v.guest ? "full" : "empty" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, parts = S.molecule({ atoms: ATOMS, bonds: BONDS }, o, t.f2), k = S.place([0, 0, 0], o);
      if (v.guest) {
        RING.forEach(function (a) {
          var p = S.place([a[1], a[2], a[3]], o);
          parts.push({ z: Math.min(k.z, p.z) - 0.01, svg: '<line stroke-width="1.2" stroke-dasharray="4 3" stroke="' + ION + '" x1="' + t.f2(k.x) + '" y1="' + t.f2(k.y) + '" x2="' + t.f2(p.x) + '" y2="' + t.f2(p.y) + '"/>' });
        });
        parts.push({ z: k.z, svg: '<circle cx="' + t.f2(k.x) + '" cy="' + t.f2(k.y) + '" r="' + t.f2(SCALE) + '" fill="#E0B48C" stroke="' + ION + '" stroke-width="1.4"/><text x="' + t.f2(k.x) + '" y="' + t.f2(k.y + 5) + '" font-size="15" fill="#1F2328" text-anchor="middle">K\u207A</text>' });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
