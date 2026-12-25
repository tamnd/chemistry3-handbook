/* P6, chapter 5: a water molecule turns about one of its three axes; see figure.yaml. The places of the atoms are those of
   structures/water.yaml in angstroms, counted from the middle of the masses. The constants of the turning are 27.877, 14.512 and
   9.285 per centimetre. The colours are those of figs/P6/_p6.py. */
chbFigure("water-turns-three-ways", (function () {
  var S = chbSpace, W = 420, H = 300, MANY = "#B45309", STORE = "#57606B", KELVIN = 1.438776877, STEPS = [27.877, 14.512, 9.285], BIG = 88;
  var mid = 0.1173 - 2 * 1.008 * 0.5865 / 18.015;
  var ATOMS = [["O", 0, 0.1173 - mid, 0], ["H", -0.7572, -0.4692 - mid, 0], ["H", 0.7572, -0.4692 - mid, 0]];
  function round(p, axis, angle) {
    var a = angle * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), i = axis % 3, j = (axis + 1) % 3, q = p.slice();   // i, j: the two others
    q[i] = p[i] * c - p[j] * s;
    q[j] = p[i] * s + p[j] * c;
    return q;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = ATOMS[1].slice(1), far = [Math.hypot(p[1], p[2]), Math.hypot(p[2], p[0]), Math.hypot(p[0], p[1])][v.axis - 1];
      return { theta: KELVIN * STEPS[v.axis - 1], far: far, say: v.angle % 360 === 0 ? "start" : v.axis === 2 && v.angle === 180 ? "same" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: BIG }, all = [], i, p, q, u = [0, 0, 0], last;
      function line(p, q, look) { return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" ' + look + "/>"; }
      u[v.axis - 1] = 1;
      for (i = -7; i < 7; i++) {
        if (Math.abs(0.2 * (i + 0.3) - ATOMS[0][v.axis]) < 0.4 && v.axis !== 3) continue;   // inside the oxygen; the third axis goes past it
        p = S.place(u.map(function (x) { return 0.2 * i * x; }), o);
        q = S.place(u.map(function (x) { return 0.2 * (i + 0.6) * x; }), o);
        all.push({ z: p.z, svg: line(p, q, 'stroke="' + STORE + '" stroke-width="1.8"') });
      }
      [1, 2].forEach(function (n) {
        if (n === 2 && v.axis === 2) return;                      // both hydrogens go on one circle
        last = null;
        for (i = 0; i <= 72; i++) {
          q = S.place(round(ATOMS[n].slice(1), v.axis, 5 * i), o);
          if (last && i % 2) all.push({ z: (last.z + q.z) / 2 - 0.3, svg: line(last, q, 'stroke="' + MANY + '" stroke-width="1.6"') });
          last = q;
        }
      });
      var now = { atoms: ATOMS.map(function (a) { return [a[0]].concat(round(a.slice(1), v.axis, v.angle)); }), bonds: [[0, 1, 1], [0, 2, 1]] };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all.concat(S.molecule(now, o, t.f2)));
    }
  };
})());
