/* P1, chapter 10: a molecule with a fixed number of electrons. The reader moves pairs into the space between two atoms, and
   each atom shows its count. */
chbFigure("dot-builder", (function () {
  var W = 400, H = 250, BAD = "#B3471B", OUTER = { H: 1, C: 4, N: 5, O: 6 };
  // atoms: symbol, x, y in bond lengths, y down; the middle atom is last. bonds: pairs of atoms. more: the bonds that take
  // the first, second and third moved pair.
  var MOL = [
    { atoms: [["N", -0.5, 0], ["N", 0.5, 0]], bonds: [[0, 1]], more: [0, 0, 0] },
    { atoms: [["O", -0.5, 0], ["O", 0.5, 0]], bonds: [[0, 1]], more: [0, 0, 0] },
    { atoms: [["O", 0, -0.75], ["H", -0.87, 0.75], ["H", 0.87, 0.75], ["C", 0, 0.25]], bonds: [[3, 0], [3, 1], [3, 2]], more: [0, 0, 0] },
    { atoms: [["H", -1, 0], ["N", 1, 0], ["C", 0, 0]], bonds: [[2, 0], [2, 1]], more: [1, 1, 1] },
    { atoms: [["O", -1, 0], ["O", 1, 0], ["C", 0, 0]], bonds: [[2, 0], [2, 1]], more: [0, 1, 0] }
  ];

  function room(s) { return s === "H" ? 2 : 8; }
  function build(v) {
    var mol = MOL[v.molecule - 1], pairs = mol.bonds.map(function () { return 1; }), i, left;
    var sum = 0, places = 0;
    for (i = 0; i < v.extra; i++) pairs[mol.more[i]] += 1;
    mol.atoms.forEach(function (a) { sum += OUTER[a[0]]; places += room(a[0]); });
    left = sum / 2 - pairs.reduce(function (a, b) { return a + b; }, 0);
    var count = mol.atoms.map(function () { return 0; }), lone = count.slice();
    mol.bonds.forEach(function (b, k) { count[b[0]] += 2 * pairs[k]; count[b[1]] += 2 * pairs[k]; });
    for (i = 0; i < count.length; i++) {
      while (left > 0 && count[i] < room(mol.atoms[i][0])) { lone[i] += 1; count[i] += 2; left -= 1; }
    }
    while (left > 0) { i = count.length - 1; lone[i] += 1; count[i] += 2; left -= 1; }
    return { mol: mol, pairs: pairs, lone: lone, count: count, electrons: sum, places: places };
  }
  // the free direction, a multiple of 45 degrees, that lies farthest from the ones in use
  function free(used) {
    var best = 0, far = -1, k, d;
    for (k = 0; k < 8; k++) {
      d = used.reduce(function (m, u) { var x = Math.abs(((k * 45 - u) % 360 + 540) % 360 - 180); return Math.min(m, x); }, 360);
      if (d > far + 0.01) { far = d; best = k * 45; }
    }
    used.push(best);
    return best * Math.PI / 180;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = build(v), shared = b.pairs.reduce(function (x, y) { return x + y; }, 0), counts = b.count.reduce(function (x, y) { return x + y; }, 0);
      var over = b.count.some(function (n, i) { return n > room(b.mol.atoms[i][0]); });
      return { electrons: b.electrons, shared: shared, counts: counts, places: b.places, say: over ? "many" : counts < b.places ? "few" : "full" };
    },
    draw: function (v, m, t) {
      var b = build(v), k = 88, at = b.mol.atoms.map(function (a) { return [W / 2 + k * a[1], H / 2 + k * a[2]]; });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', used = at.map(function () { return []; });
      b.mol.bonds.forEach(function (e, n) {
        var p = at[e[0]], q = at[e[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / l, (q[1] - p[1]) / l], i, off;
        used[e[0]].push(Math.atan2(u[1], u[0]) * 180 / Math.PI);
        used[e[1]].push(Math.atan2(-u[1], -u[0]) * 180 / Math.PI);
        for (i = 0; i < b.pairs[n]; i++) {
          off = 6 * (i - (b.pairs[n] - 1) / 2);
          out += '<line class="' + (i ? "path" : "line") + '" x1="' + t.f2(p[0] + 17 * u[0] - off * u[1]) + '" y1="' + t.f2(p[1] + 17 * u[1] + off * u[0]) +
            '" x2="' + t.f2(q[0] - 17 * u[0] - off * u[1]) + '" y2="' + t.f2(q[1] - 17 * u[1] + off * u[0]) + '"/>';
        }
      });
      b.mol.atoms.forEach(function (a, i) {
        var p = at[i], j, w, right = b.count[i] === room(a[0]);
        out += '<text class="lab" style="font-size:20px" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 7) + '" text-anchor="middle">' + a[0] + "</text>";
        for (j = 0; j < b.lone[i]; j++) {
          w = free(used[i]);
          [-4, 4].forEach(function (s) {
            out += '<circle class="dot" r="2.3" cx="' + t.f2(p[0] + 18 * Math.cos(w) - s * Math.sin(w)) + '" cy="' + t.f2(p[1] + 18 * Math.sin(w) + s * Math.cos(w)) + '"/>';
          });
        }
        w = free(used[i]);
        out += '<text class="lab" x="' + t.f2(p[0] + 37 * Math.cos(w)) + '" y="' + t.f2(p[1] + 37 * Math.sin(w) + 4) + '" text-anchor="middle" style="fill:' +
          (right ? "var(--accent, #0f6868)" : BAD) + '">' + b.count[i] + "/" + room(a[0]) + "</text>";
      });
      return out;
    }
  };
})());
