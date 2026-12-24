/* P6, chapter 5: water, ammonia or methane goes round one of its axes; see figure.yaml. The start stays on the page as a
   shadow, and a ring marks one hydrogen. The places of the atoms are those of structures/, in angstroms; methane stands with one
   hydrogen upwards. The colours are those of figs/P6/_p6.py. */
chbFigure("counting-turns", (function () {
  var S = chbSpace, W = 420, H = 300, MANY = "#B45309", ENERGY = "#BE123C", STORE = "#57606B", r = 1.087, low = -r / 3, out = r * Math.sqrt(8) / 3;
  function foot(i) { var a = Math.PI / 3 + 2 * Math.PI * i / 3; return ["H", out * Math.sin(a), low, out * Math.cos(a)]; }
  var KINDS = [
    { turns: 2, all: 2, atoms: [["O", 0, 0.3, 0], ["H", -0.7572, -0.2865, 0], ["H", 0.7572, -0.2865, 0]], bonds: [[0, 1, 1], [0, 2, 1]], first: 1 },
    { turns: 3, all: 3, atoms: [["N", 0, 0.2, 0], ["H", -0.9377, -0.1816, 0], ["H", 0.4689, -0.1816, 0.8121], ["H", 0.4689, -0.1816, -0.8121]], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]], first: 1 },
    { turns: 3, all: 12, atoms: [["C", 0, 0, 0], ["H", 0, r, 0], foot(0), foot(1), foot(2)], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]], first: 2 }];
  function round(m, angle) {
    var a = angle * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
    return { atoms: m.atoms.map(function (p) { return [p[0], p[1] * c + p[3] * s, p[2], p[3] * c - p[1] * s]; }), bonds: m.bonds };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = KINDS[v.kind - 1], one = 360 / m.turns;
      return { fits: Math.min(m.turns, Math.floor(v.angle / one) + 1), turns: m.turns, all: m.all,
        say: v.angle % one !== 0 ? "between" : v.angle % 360 === 0 ? "start" : "fits" };
    },
    draw: function (v, m, t) {
      var k = KINDS[v.kind - 1], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 82 }, now = round(k, v.angle), all = [], i, a, p, q;
      var shadow = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 82, ghost: true };
      function line(p, q, look) { return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" ' + look + "/>"; }
      for (i = -8; i < 8; i++) {
        if (k.atoms.some(function (a) { return a[1] === 0 && Math.abs(0.19 * (i + 0.3) - a[2]) < (a[0] === "H" ? 0.27 : 0.39); })) continue;   // inside an atom
        p = S.place([0, 0.19 * i, 0], o);
        q = S.place([0, 0.19 * (i + 0.6), 0], o);
        all.push({ z: p.z, svg: line(p, q, 'stroke="' + STORE + '" stroke-width="1.6"') });
      }
      S.molecule(k, shadow, t.f2).forEach(function (piece) { all.push({ z: piece.z - 0.02, svg: '<g opacity="0.35">' + piece.svg + "</g>" }); });
      all = all.concat(S.molecule(now, o, t.f2));
      a = now.atoms[k.first];
      p = S.place([a[1], a[2], a[3]], o);
      all.push({ z: p.z + 0.01, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(0.25 * 82 * p.f + 3) + '" fill="none" stroke="' + ENERGY + '" stroke-width="2.4"/>' });
      if (v.angle > 0) {
        var d = "", big = 0.42;
        for (i = 0; i <= 40; i++) {
          a = v.angle * i / 40 * Math.PI / 180;
          p = S.place([big * Math.sin(a), -1.3, big * Math.cos(a)], o);
          d += (d ? "L" : "M") + t.f2(p.x) + " " + t.f2(p.y);
        }
        all.push({ z: -1.4, svg: '<path d="' + d + '" fill="none" stroke="' + MANY + '" stroke-width="2.4"/><circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="3.6" fill="' + MANY + '"/>' });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
    }
  };
})());
