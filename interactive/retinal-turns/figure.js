/* O2, chapter 3: the chain of retinal in the crystal 1U19 of rhodopsin (PDB, CC0 1.0), and the same after a turn about the bond 11-12. The
   places are those of POCKET in figs/O2/_o2_03.py, and the turn is that of turn_bond there. */
chbFigure("retinal-turns", (function () {
  var S = chbSpace, W = 440, H = 246, DARK = 41;
  var ATOMS = [["C", -1.866, -1.797, -1.897], ["C", -2.779, -1.228, -0.835], ["C", -2.691, 0.022, -0.153], ["C", -3.888, 0.48, 0.798],
    ["C", -4.942, -0.621, 1.07], ["C", -5.189, -1.581, -0.052], ["C", -3.911, -2.216, -0.567], ["C", -4.678, 1.676, 0.204],
    ["C", -3.393, 0.894, 2.224], ["C", -1.475, 0.904, -0.282], ["C", -0.158, 0.613, -0.494], ["C", 1.033, 1.474, -0.518], ["C",
    2.233, 0.815, -0.583], ["C", 3.548, 1.439, -0.536], ["C", 4.719, 0.696, -0.468], ["C", 5.072, -0.53, 0.3], ["C", 6.379,
    -0.862, 0.191], ["C", 7.086, -1.859, 0.929], ["C", 4.077, -1.301, 1.138], ["C", 0.823, 2.982, -0.468], ["N", 8.268, -2.255,
    0.476], ["C", 9.19, -3.369, 0.786], ["C", 8.825, -4.848, 0.764], ["C", 7.388, -5.285, 0.552], ["C", 7.332, -6.763, 0.241],
    ["C", 5.899, -7.173, 0.117], ["C", 11.141, 2.191, -3.09], ["C", 11.639, 1.072, -2.208], ["C", 10.516, 0.234, -1.657], ["O",
    9.563, 0.836, -1.117], ["O", 10.583, -1.016, -1.76]];
  var BONDS = [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [3, 7, 1], [3, 8, 1], [2, 9, 1], [9, 10, 2],
    [10, 11, 1], [11, 12, 2], [12, 13, 1], [13, 14, 2], [14, 15, 1], [15, 16, 2], [16, 17, 1], [15, 18, 1], [11, 19, 1], [17,
    20, 2], [20, 21, 1], [21, 22, 1], [22, 23, 1], [23, 24, 1], [24, 25, 1], [26, 27, 1], [27, 28, 1], [28, 29, 2], [28, 30, 1]];
  ATOMS = ATOMS.slice(0, 20);
  BONDS = BONDS.filter(function (b) { return Math.max(b[0], b[1]) < 20; });
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function along(a, s, b) { return [a[0] + s * b[0], a[1] + s * b[1], a[2] + s * b[2]]; }

  /* the places with the angle of the chain at the bond 11-12 set to -degrees; the half with the ring stays */
  function turned(degrees) {
    var q = ATOMS.map(function (a) { return a.slice(1); }), o = q[13], u = sub(q[14], o), n = Math.sqrt(dot(u, u));
    u = u.map(function (x) { return x / n; });
    var b = sub(q[12], o), d = sub(q[15], q[14]), v = along(b, -dot(b, u), u), w = along(d, -dot(d, u), u);
    var g = -degrees * Math.PI / 180 - Math.atan2(dot(cross(u, v), w), dot(v, w));
    [15, 16, 17, 18].forEach(function (i) {
      var r = sub(q[i], o), p = along(o, Math.cos(g), r);
      q[i] = along(along(p, Math.sin(g), cross(u, r)), dot(u, r) * (1 - Math.cos(g)), u);
    });
    return q;
  }
  function length(q) { var d = sub(q[2], q[17]); return Math.sqrt(dot(d, d)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.angle, long = length(turned(a));
      return { length: long, more: long - length(turned(DARK)),
        say: a === DARK ? "dark" : a === 180 ? "light" : a < 60 ? "near" : a > 150 ? "far" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [[70, DARK, vi ? "trước khi có ánh sáng" : "before the light"], [181, v.angle, v.angle === 180 ? (vi ? "sau khi có ánh sáng" : "after the light") : (vi ? "liên kết đang xoay" : "the bond turns")]].forEach(function (row) {
        var q = turned(row[1]), o = { turn: 0, tilt: 0, cx: 113, cy: row[0], scale: 18.3 };
        var p = q.map(function (a) { return S.place(a, o); });
        out += '<line x1="' + t.f2(p[13].x) + '" y1="' + t.f2(p[13].y) + '" x2="' + t.f2(p[14].x) + '" y2="' + t.f2(p[14].y) + '" style="stroke:#B45309;stroke-opacity:0.4;stroke-width:17"/>';
        out += '<line x1="' + t.f2(p[2].x) + '" y1="' + t.f2(p[2].y) + '" x2="' + t.f2(p[17].x) + '" y2="' + t.f2(p[17].y) + '" style="stroke:#1D4ED8;stroke-width:1.4;stroke-dasharray:5 4"/>';
        out += S.paint(S.molecule({ atoms: ATOMS.map(function (a, i) { return [a[0]].concat(q[i]); }), bonds: BONDS }, o, t.f2));
        [row[2], (vi ? "góc ở 11-12: " : "angle at 11-12: ") + row[1] + "°", (vi ? "vòng đến đầu mút: " : "ring to end: ") + t.num(length(q), 1) + " Å"].forEach(function (s, k) {
          out += '<text class="lab" x="284" y="' + (row[0] - 16 + 17 * k) + '">' + s + "</text>";
        });
      });
      return out;
    },
  };
})());
