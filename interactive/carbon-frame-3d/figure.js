/* O1, chapter 1: four carbon skeletons with ten atoms. The places are those of the records in structures/, calculated shapes, turned
   so that no atom hides another one at the start. A carbon has four bonds, so the count of the hydrogens follows from the skeleton. */
chbFigure("carbon-frame-3d", (function () {
  var S = chbSpace, W = 440, H = 220, SAY = ["chain", "branch", "ring", "cage"], SCALE = [28, 28, 34, 40];
  var M = [
    { name: "decane",
      atoms: [["C", -5.016, 1.002, 0.158], ["C", -4.004, -0.038, -0.296], ["C", -2.595, 0.304, 0.185], ["C", -1.58, -0.744, -0.273],
        ["C", -0.169, -0.402, 0.21], ["C", 0.845, -1.45, -0.254], ["C", 2.255, -1.22, 0.296], ["C", 2.912, 0.059, -0.227], ["C", 4.357, 0.179, 0.261],
        ["C", 5.016, 1.45, -0.254]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1]] },
    { name: "2-methylnonane",
      atoms: [["C", -4.615, 0.033, -0.264], ["C", -3.396, -0.212, -1.139], ["C", -2.124, -0.343, -0.302], ["C", -0.899, -0.589, -1.185],
        ["C", 0.375, -0.72, -0.347], ["C", 1.598, -0.961, -1.234], ["C", 2.885, -1.224, -0.443], ["C", 3.337, -0.094, 0.502],
        ["C", 4.615, -0.514, 1.234], ["C", 3.574, 1.224, -0.236]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [7, 9, 1]] },
    { name: "cyclodecane",
      atoms: [["C", -1.884, 1.315, -0.498], ["C", -1.868, 0, -1.292], ["C", -1.884, -1.315, -0.498], ["C", -0.669, -1.654, 0.371],
        ["C", 0.669, -1.654, -0.371], ["C", 1.884, -1.315, 0.498], ["C", 1.868, 0, 1.292], ["C", 1.884, 1.315, 0.498], ["C", 0.669, 1.654, -0.371],
        ["C", -0.669, 1.654, 0.371]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 0, 1]] },
    { name: "adamantane",
      atoms: [["C", -0.414, 0.615, 1.623], ["C", 1.045, 0.4, 1.184], ["C", 1.367, 1.349, 0.016], ["C", 0.424, 1.069, -1.168],
        ["C", -1.032, 1.28, -0.716], ["C", -1.367, 0.331, 0.448], ["C", -1.176, -1.124, -0.016], ["C", 0.279, -1.349, -0.464],
        ["C", 1.222, -1.055, 0.716], ["C", 0.604, -0.39, -1.623]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 0, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 1, 1], [7, 9, 1], [9, 3, 1]] }
  ];
  function near(m, i) {
    var out = [];
    m.bonds.forEach(function (b) { if (b[0] === i) out.push(b[1]); if (b[1] === i) out.push(b[0]); });
    return out;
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
      var m = M[v.show - 1], many = m.atoms.map(function (a, i) { return near(m, i).length; });
      return { bonds: m.bonds.length, ends: many.filter(function (n) { return n === 1; }).length,
        hydrogens: many.reduce(function (s, n) { return s + 4 - n; }, 0), say: SAY[v.show - 1] };
    },
    draw: function (v, m, t) {
      var one = M[v.show - 1], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 98, scale: SCALE[v.show - 1] };
      fit(one.atoms.map(function (a) { return a.slice(1).concat(0.36); }), o, [2, W - 2, 2, 196]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        S.paint(S.molecule(one, o, t.f2)) +
        '<text class="lab" x="' + W / 2 + '" y="' + (H - 9) + '" text-anchor="middle">' + one.name + "</text>";
    },
  };
})());
