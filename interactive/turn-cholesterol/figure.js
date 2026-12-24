/* F5, chapter 11: cholesterol without its hydrogens, turned by the reader. The bonds in rings are blue. The places are those of
   structures/cholesterol.yaml, a calculated shape, in angstroms, and turned as a whole. The still twin is
   figs/F5/f5-11-space.py. */
chbFigure("turn-cholesterol", (function () {
  var S = chbSpace, W = 340, H = 312, SCALE = 17, BLUE = "#1D4ED8", RED = "#C30503";
  var AT = [[-3.286, -2.131, 0.463], [-3.347, -0.621, 0.716], [-4.66, -0.031, 0.133], [-5.936, -0.58, 0.784], [-7.196, 0.213, 0.411],
    [-7.525, 0.28, -1.093], [-7.726, -1.106, -1.708], [-8.78, 1.129, -1.309], [-2.113, 0.126, 0.125], [-2.152, 1.652, 0.441],
    [-0.701, 2.136, 0.547], [0.113, 0.95, 0.056], [-0.672, -0.283, 0.569], [-0.067, -1.503, -0.15], [1.444, -1.636, 0.11],
    [2.253, -0.356, -0.217], [1.609, 0.92, 0.39], [2.313, 2.175, -0.149], [3.804, 2.054, -0.195], [4.484, 0.901, -0.056],
    [3.792, -0.457, 0.136], [4.444, -1.502, -0.819], [5.972, -1.524, -0.78], [6.554, -0.143, -1.062], [5.997, 0.904, -0.095],
    [7.975, -0.2, -0.955], [4.006, -0.899, 1.603], [-0.599, -0.468, 2.104]];
  var BONDS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [5, 7], [1, 8], [8, 9], [9, 10], [10, 11], [11, 12], [12, 8], [12, 13], [13, 14],
    [14, 15], [15, 16], [16, 11], [16, 17], [17, 18], [18, 19], [19, 20], [20, 15], [20, 21], [21, 22], [22, 23], [23, 24], [24, 19], [23, 25],
    [20, 26], [12, 27]];
  var OXYGEN = 25;

  function joined(leave) {                                       // are the ends of this bond held together without it?
    var seen = {}, todo = [BONDS[leave][0]];
    seen[todo[0]] = true;
    while (todo.length) {
      var k = todo.pop();
      BONDS.forEach(function (b, i) {
        var j = b[0] === k ? b[1] : b[1] === k ? b[0] : -1;
        if (i !== leave && j >= 0 && !seen[j]) { seen[j] = true; todo.push(j); }
      });
    }
    return !!seen[BONDS[leave][1]];
  }
  var RING = BONDS.map(function (_, i) { return joined(i); });

  function spots(v) { return AT.map(function (p) { return S.place(p, { turn: v.turn, tilt: v.tilt, cx: W / 2 + 4, cy: H / 2, scale: SCALE }, true); }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var y = spots(v).map(function (p) { return p.y; }), rad = Math.PI / 180, up = Math.abs(Math.cos(v.turn * rad) * Math.cos(v.tilt * rad));
      return { high: 100 * (Math.max.apply(null, y) - Math.min.apply(null, y)) / SCALE, rings: BONDS.length - AT.length + 1,
        say: up >= Math.cos(25.5 * rad) ? "above" : up <= Math.cos(64.5 * rad) ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var at = spots(v), pieces = [];
      function hue(what, colour) { return what + ":color-mix(in srgb, " + colour + " 76%, var(--ink, #1a1a1a))"; }
      BONDS.forEach(function (b, i) {
        var p = at[b[0]], q = at[b[1]];
        pieces.push({ z: (p.z + q.z) / 2, svg: '<path d="M' + t.f2(p.x) + " " + t.f2(p.y) + "L" + t.f2(q.x) + " " + t.f2(q.y) + '" stroke-linecap="round" stroke-width="' + (RING[i] ? 4 : 2.4) + '" style="' +
          (RING[i] ? hue("stroke", BLUE) : "stroke:currentColor;stroke-opacity:0.55") + '"/>' });
      });
      at.forEach(function (p, i) {
        var c = 'cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="4.2"';
        pieces.push({ z: p.z + 0.01, svg: "<circle " + c + ' class="bg"/><circle ' + c + ' stroke="currentColor" stroke-width="1" fill="' + (i === OXYGEN ? RED : "none") + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
