/* A1, chapter 4: citric acid that turns, and its three protons that can leave. The places of the atoms are those of
   structures/citric-acid.yaml, a calculated shape of the whole molecule; the ions keep it here, and only the protons go.
   The still picture is figs/A1/a1-04-citrate-turn.py. */
chbFigure("citrate-turn", (function () {
  var S = chbSpace, W = 420, H = 264, SCALE = 29;
  var ATOMS = [["O", -2.923, 1.744, -0.504], ["C", -2.212, 0.659, -0.141], ["O", -2.706, -0.455, -0.191],
    ["C", -0.822, 1.018, 0.306], ["C", -0.004, -0.227, 0.676], ["O", -0.636, -0.856, 1.807], ["C", 0.096, -1.172, -0.538],
    ["O", 0.413, -0.864, -1.675], ["O", -0.236, -2.445, -0.235], ["C", 1.408, 0.121, 1.153], ["C", 2.266, 0.732, 0.086],
    ["O", 2.18, 1.872, -0.337], ["O", 3.176, -0.126, -0.407], ["H", -3.799, 1.394, -0.771], ["H", -0.354, 1.57, -0.515],
    ["H", -0.92, 1.674, 1.179], ["H", -1.286, -1.489, 1.436], ["H", -0.163, -2.929, -1.085], ["H", 1.91, -0.778, 1.538],
    ["H", 1.379, 0.811, 2.005], ["H", 3.624, 0.375, -1.122]];
  var BONDS = [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 1], [4, 5, 1], [4, 6, 1], [6, 7, 2], [6, 8, 1], [4, 9, 1],
    [9, 10, 1], [10, 11, 2], [10, 12, 1], [0, 13, 1], [3, 14, 1], [3, 15, 1], [5, 16, 1], [8, 17, 1], [9, 18, 1],
    [9, 19, 1], [12, 20, 1]];
  var LEAVE = [[13, 0], [17, 8], [20, 12]];                    // the proton, and the oxygen atom that holds it
  var MASS = { C: 12.011, H: 1.008, O: 15.999 };                // g/mol

  function left(n) {                                           // the molecule without its first n protons
    var gone = LEAVE.slice(0, n).map(function (p) { return p[0]; }), at = [], atoms = [];
    ATOMS.forEach(function (a, i) { if (gone.indexOf(i) < 0) { at[i] = atoms.length; atoms.push(a); } });
    return { atoms: atoms, bonds: BONDS.filter(function (b) { return at[b[0]] !== undefined && at[b[1]] !== undefined; })
      .map(function (b) { return [at[b[0]], at[b[1]], b[2]]; }) };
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
      return { z: -v.gone, atoms: ATOMS.length - v.gone, say: ["whole", "one", "two", "three"][v.gone],
        g: ATOMS.reduce(function (s, a) { return s + MASS[a[0]]; }, 0) - v.gone * MASS.H };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 128, scale: SCALE }, out = [], signs = [];
      fit(ATOMS.map(function (a) { return a.slice(1).concat(0.36); }), o, [2, W - 2, 2, H - 2]);
      LEAVE.forEach(function (pair, k) {
        var a = ATOMS[pair[k < v.gone ? 1 : 0]], p = S.place([a[1], a[2], a[3]], o), r = o.scale * (k < v.gone ? 0.68 : 0.55);
        out.push('<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="' + (k < v.gone ? "#1D4ED8" : "#8FB2F5") + '"/>');
        if (k < v.gone) signs.push('<text class="lab" x="' + t.f2(p.x + r + 3) + '" y="' + t.f2(p.y - r + 7) + '">\u2212</text>');
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><g opacity="0.5">' + out.join("") + "</g>" +
        S.paint(S.molecule(left(v.gone), o, t.f2)) + signs.join("");
    },
  };
})());
