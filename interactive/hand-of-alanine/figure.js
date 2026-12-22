/* F1, chapter 8: the two forms of alanine with the arrows from the middle carbon to N, to COOH and to CH3, and their triple
   product after each turn. */
chbFigure("hand-of-alanine", (function () {
  var S = chbSpace, W = 420, H = 300, MID = 1, ENDS = [2, 3, 0], COLOUR = ["#2F6690", "#B3471B", "#0F6868"];
  var ATOMS = [["C", -1.461, 1.211, 0.219], ["C", -0.732, 0.024, -0.395], ["N", -1.349, -1.233, 0.088], ["C", 0.765, 0.075, -0.058],
    ["O", 1.466, 1.072, 0.011], ["O", 1.311, -1.148, 0.135], ["H", -1.058, 2.155, -0.165], ["H", -2.53, 1.185, -0.019],
    ["H", -1.352, 1.229, 1.31], ["H", -0.819, 0.053, -1.486], ["H", -0.739, -1.999, -0.213], ["H", -1.293, -1.254, 1.106],
    ["H", 2.256, -0.954, 0.312]];
  var BONDS = [[0, 1, 1], [1, 2, 1], [1, 3, 1], [3, 4, 2], [3, 5, 1], [0, 6, 1], [0, 7, 1], [0, 8, 1], [1, 9, 1], [2, 10, 1], [2, 11, 1],
    [5, 12, 1]];
  function form(n) {
    return { atoms: ATOMS.map(function (a) { return [a[0], a[1], n === 2 ? -a[2] : a[2], a[3]]; }), bonds: BONDS };
  }
  function ways(v) {
    var at = form(v.form).atoms.map(function (a) { return S.view(a.slice(1), v.turn, v.tilt); });
    return ENDS.map(function (i) { return at[i].map(function (x, k) { return x - at[MID][k]; }); });
  }
  function clean(x) { return Math.round(1000 * x) / 1000; }
  function arrow(p, q, colour, t) {
    var dx = q.x - p.x, dy = q.y - p.y, l = Math.hypot(dx, dy), h = 11, x, y;
    if (l < 6) return "";
    h = Math.min(h, 0.6 * l); dx /= l; dy /= l; x = q.x - h * dx; y = q.y - h * dy;
    return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="' + colour +
      '" stroke-width="5"/><polygon fill="' + colour + '" points="' + t.f2(q.x) + "," + t.f2(q.y) + " " + t.f2(x - 0.55 * h * dy) + "," +
      t.f2(y + 0.55 * h * dx) + " " + t.f2(x + 0.55 * h * dy) + "," + t.f2(y - 0.55 * h * dx) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var w = ways(v), a = w[0], b = w[1], c = w[2];
      var T = a[0] * (b[1] * c[2] - b[2] * c[1]) + a[1] * (b[2] * c[0] - b[0] * c[2]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
      return { first: clean(a[0]), triple: clean(T), say: T > 0 ? "plus" : "minus" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 205, cy: 150, scale: 47 }, mol = form(v.form), pieces = S.molecule(mol, o, t.f2);
      var p = mol.atoms[MID].slice(1);
      ENDS.forEach(function (i, n) {
        var q = mol.atoms[i].slice(1), d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        var ends = [0.36 / d, 1 - 0.36 / d].map(function (s) {
          return S.place(p.map(function (x, k) { return x + s * (q[k] - x); }), o);
        });
        pieces.push({ z: (S.place(p, o).z + S.place(q, o).z) / 2 + 0.05, svg: arrow(ends[0], ends[1], COLOUR[n], t) });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
