/* P5, chapter 3: four small molecules with their three axes through the middle of mass. The lengths are in angstroms and are those of figs/P5/_p5_03_shapes.py: C-O 1.160;
   N-H 1.012 and 106.7 degrees; C-H 1.087; O-H 0.958 and 104.5 degrees. y goes up, and the special axis of each molecule stands on y. */
chbFigure("four-shapes", (function () {
  var S = chbSpace, W = 420, H = 270, RAD = Math.PI / 180, M = { H: 1.00782503, C: 12, N: 14.0030740, O: 15.9949146 }, REACH = 1.65;
  var KINDS = [["#0F766E", ""], ["#C2410C", "7 5"], ["#7E22CE", "2 4"]];

  function middle(atoms, bonds) {
    var sum = 0, c = [0, 0, 0];
    atoms.forEach(function (a) { sum += M[a[0]]; [0, 1, 2].forEach(function (k) { c[k] += M[a[0]] * a[k + 1]; }); });
    return { atoms: atoms.map(function (a) { return [a[0], a[1] - c[0] / sum, a[2] - c[1] / sum, a[3] - c[2] / sum]; }), bonds: bonds };
  }
  function ammonia() {
    var d = 1.012, side = 2 * d * Math.sin(106.7 / 2 * RAD), r = side / Math.sqrt(3), atoms = [["N", 0, Math.sqrt(d * d - r * r), 0]];
    [0, 120, 240].forEach(function (a) { atoms.push(["H", r * Math.cos(a * RAD), 0, -r * Math.sin(a * RAD)]); });
    return middle(atoms, [[0, 1, 1], [0, 2, 1], [0, 3, 1]]);
  }
  var q = 1.087 / Math.sqrt(3), half = 104.5 / 2 * RAD;
  var ALL = [
    { name: "CO₂", m: middle([["C", 0, 0, 0], ["O", 0, 1.16, 0], ["O", 0, -1.16, 0]], [[0, 1, 2], [0, 2, 2]]) },
    { name: "NH₃", m: ammonia() },
    { name: "CH₄", m: middle([["C", 0, 0, 0], ["H", q, q, -q], ["H", q, -q, q], ["H", -q, -q, -q], ["H", -q, q, q]], [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]]) },
    { name: "H₂O", m: middle([["O", 0, 0.958 * Math.cos(half), 0], ["H", 0.958 * Math.sin(half), 0, 0], ["H", -0.958 * Math.sin(half), 0, 0]], [[0, 1, 1], [0, 2, 1]]) }];

  function moments(mol) {                         // around x, y and z of the page before the turn
    return [0, 1, 2].map(function (k) {
      return mol.atoms.reduce(function (s, a) { return s + M[a[0]] * (a[1] * a[1] + a[2] * a[2] + a[3] * a[3] - a[k + 1] * a[k + 1]); }, 0);
    });
  }
  function same(a, b) { return Math.abs(a - b) < 0.001 * Math.max(a, b, 1); }
  function kinds(i) {                             // axes with equal moments have one kind of line
    var seen = [], out = [];
    [0, 2, 1].forEach(function (axis) {           // the upright axis comes last, as in the still picture
      for (var k = 0; k < seen.length; k++) if (same(seen[k], i[axis])) break;
      if (k === seen.length) seen.push(i[axis]);
      out[axis] = k;
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var i = moments(ALL[v.n - 1].m).sort(function (a, b) { return a - b; });
      return { a: i[0], b: i[1], c: i[2], say: ["stick", "top", "ball", "crooked"][v.n - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", it = ALL[v.n - 1], o = { turn: v.turn, tilt: v.tilt, cx: 285, cy: H / 2, scale: 66 }, i = moments(it.m), kind = kinds(i), pieces = S.molecule(it.m, o, t.f2), out = [], y = 84;
      kind.forEach(function (k, axis) {
        [-1, 1].forEach(function (s) {
          var p = [0, 0, 0], a, b;
          a = S.place(p, o); p[axis] = s * REACH; b = S.place(p, o);
          pieces.push({ z: b.z / 2 - 0.3, svg: '<path fill="none" stroke="' + KINDS[k][0] + '" stroke-width="2.4" stroke-dasharray="' + (KINDS[k][1] || "none") + '" d="M' + t.f2(a.x) + " " + t.f2(a.y) + "L" + t.f2(b.x) + " " + t.f2(b.y) + '"/>' });
        });
      });
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', pieces.sort(function (a, b) { return a.z - b.z; }).map(function (p) { return p.svg; }).join(""));
      out.push('<text class="lab" style="font-size:20px" x="14" y="34">' + it.name + "</text>", '<text class="lab" x="14" y="62">' + (vi ? "moment, u Å²" : "moment, u Å²") + "</text>");
      [0, 1, 2].forEach(function (k) {
        var n = kind.filter(function (x) { return x === k; }).length;
        if (!n) return;
        out.push('<path fill="none" stroke="' + KINDS[k][0] + '" stroke-width="2.4" stroke-dasharray="' + (KINDS[k][1] || "none") + '" d="M14 ' + (y - 4) + 'h30"/>',
          '<text class="lab" x="52" y="' + y + '">' + n + " × " + t.num(i[kind.indexOf(k)], 2) + "</text>");
        y += 22;
      });
      return out.join("");
    },
  };
})());
