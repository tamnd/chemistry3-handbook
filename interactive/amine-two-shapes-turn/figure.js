/* O3, chapter 9: N-methylpiperidine as an ideal chair with the methyl group outward or upright, to turn. The places are those of
   chair_amine in figs/O3/_o3_09.py. In space y is the way up. */
chbFigure("amine-two-shapes-turn", (function () {
  var S = chbSpace, W = 440, H = 260, RING = 1.5, NC = 1.46, CH = 1.09, R = Math.sqrt(8 / 9), LONE = "#6B4E8A", INK = { 1: "#4C5FA8", 2: "#8A6A2B" };
  function add(p, d, len) { return [0, 1, 2].map(function (i) { return p[i] + len * d[i]; }); }
  function apart(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  /* the atoms as [symbol, place], the bonds as pairs of numbers, and the lone pair */
  function amine(which) {
    var atoms = [], bonds = [], ends = [], k, a, s, u, way, other, side, third, c, w;
    for (k = 0; k < 6; k++) {
      a = k * Math.PI / 3;
      s = k % 2 ? -1 : 1;
      u = [Math.cos(a), 0, -Math.sin(a)];
      atoms.push([k ? "C" : "N", [RING * R * u[0], RING * s / 6, RING * R * u[2]]]);
      ends.push([[0, s, 0], [R * u[0], -s / 3, R * u[2]]]);
      bonds.push([k, (k + 1) % 6]);
    }
    for (k = 1; k < 6; k++) ends[k].forEach(function (d) { atoms.push(["H", add(atoms[k][1], d, CH)]); bonds.push([k, atoms.length - 1]); });
    way = ends[0][which === 2 ? 0 : 1];
    other = ends[0][which === 2 ? 1 : 0];
    atoms.push(["C", add(atoms[0][1], way, NC)]);
    c = atoms.length - 1;
    bonds.push([0, c]);
    third = cross(way, [0, 0, 1]);
    w = Math.hypot(third[0], third[1], third[2]);
    side = third.map(function (q) { return q / w; });
    if (side[0] * other[0] + side[1] * other[1] > 0) side = side.map(function (q) { return -q; });   /* opposite the lone pair */
    third = cross(way, side);
    for (k = 0; k < 3; k++) {
      a = 2 * k * Math.PI / 3;
      atoms.push(["H", add(atoms[c][1], [0, 1, 2].map(function (i) { return way[i] / 3 + R * (Math.cos(a) * side[i] + Math.sin(a) * third[i]); }), CH)]);
      bonds.push([c, atoms.length - 1]);
    }
    return { atoms: atoms, bonds: bonds, methyl: c, lone: add(atoms[0][1], other, 0.95) };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = amine(v.shape), near = 9, k;
      for (k = 6; k < 16; k++) near = Math.min(near, apart(m.atoms[m.methyl][1], m.atoms[k][1]));
      return { near: near, say: v.shape === 1 ? "outward" : "upright" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = amine(v.shape), o = { turn: v.turn, tilt: v.tilt, cx: 160, cy: 132, scale: 33 }, all = [], RAD = { N: 13, C: 12, H: 8 };
      var FILL = { N: "#1D4ED8", C: "#3A3D42", H: "#FFFFFF" };
      g.bonds.forEach(function (b) {
        var p = g.atoms[b[0]][1], q = g.atoms[b[1]][1], ink = b[0] === 0 && b[1] === g.methyl ? INK[v.shape] : "currentColor", a = S.place(p, o), z = S.place(q, o);
        all.push({ z: (a.z + z.z) / 2 - 0.3, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(z.x) + '" y2="' + t.f2(z.y) + '" stroke="' + ink + '" stroke-width="' + (ink === "currentColor" ? 2.6 : 5) + '"/>' });
      });
      g.atoms.forEach(function (one, i) {
        var a = S.place(one[1], o), sym = one[0], r = RAD[sym] * a.f, own = i === g.methyl;
        all.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + (own ? INK[v.shape] : FILL[sym]) + '" stroke="#1F2328" stroke-width="0.8"/>' + (sym === "H" ? "" : '<text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 4) + '" text-anchor="middle" font-size="11" fill="#FFFFFF">' + sym + "</text>") });
      });
      var l = S.place(g.lone, o), n = S.place(g.atoms[0][1], o), dx = l.x - n.x, dy = l.y - n.y, len = Math.hypot(dx, dy) || 1;
      all.push({ z: l.z, svg: [-3.5, 3.5].map(function (s) { return '<circle cx="' + t.f2(l.x - s * dy / len) + '" cy="' + t.f2(l.y + s * dx / len) + '" r="2.6" fill="' + LONE + '"/>'; }).join("") });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += '<circle cx="295" cy="20" r="6" fill="' + INK[v.shape] + '"/><text class="lab" x="307" y="24">' + (vi ? "C của nhóm methyl" : "C of the methyl") + "</text>";
      out += '<circle cx="292" cy="40" r="2.6" fill="' + LONE + '"/><circle cx="299" cy="40" r="2.6" fill="' + LONE + '"/><text class="lab" x="307" y="44">' + (vi ? "cặp electron tự do" : "lone pair") + "</text>";
      out += '<text class="lab" x="12" y="24">' + (v.shape === 1 ? (vi ? "dạng A: hướng ra" : "shape A: outward") : (vi ? "dạng B: đứng" : "shape B: upright")) + "</text>";
      return out;
    }
  };
})());
