/* O3, chapter 3: ethane with balls of 1.20 angstroms on its hydrogen atoms, and one end that turns; see figure.yaml. */
chbFigure("do-they-touch", (function () {
  var S = chbSpace, W = 420, H = 250, SCALE = 40, BALL = 1.20, RAD = Math.PI / 180;
  var CC = 1.536, CH = 1.091, lean = Math.asin(Math.sin(54 * RAD) * 2 / Math.sqrt(3));
  var OUT = CH * Math.sin(lean), ALONG = CC / 2 + CH * Math.cos(lean);

  // the left end stands still, the right end is turned; the first H of the left end points up
  function ethane(angle) {
    var atoms = [["C", -CC / 2, 0, 0], ["C", CC / 2, 0, 0]], bonds = [[0, 1, 1]], side, i, a;
    for (side = 0; side < 2; side++) for (i = 0; i < 3; i++) {
      a = (120 * i + side * angle) * RAD;
      atoms.push(["H", side ? ALONG : -ALONG, OUT * Math.cos(a), OUT * Math.sin(a)]);
      bonds.push([side, atoms.length - 1, 1]);
    }
    return { atoms: atoms, bonds: bonds };
  }
  function pairs(m) {
    var out = [], i, j;
    for (i = 2; i < 5; i++) for (j = 5; j < 8; j++) out.push([i, j, Math.hypot(m.atoms[i][1] - m.atoms[j][1], m.atoms[i][2] - m.atoms[j][2], m.atoms[i][3] - m.atoms[j][3])]);
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var near = Math.min.apply(null, pairs(ethane(v.angle)).map(function (p) { return p[2]; }));
      return { near: near, say: near < 2 * BALL ? "cut" : "free" };
    },
    draw: function (v, m, t) {
      var a = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, e = ethane(v.angle), parts = S.molecule(e, a, t.f2);
      e.atoms.forEach(function (atom, i) {
        if (i < 2) return;
        var q = S.place([atom[1], atom[2], atom[3]], a), colour = i < 5 ? "#1D4ED8" : "#B45309";
        parts.push({ z: q.z - 0.02, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(SCALE * BALL * q.f) + '" fill="' + colour +
          '" fill-opacity="0.13" stroke="' + colour + '" stroke-width="1.1"/>' });
      });
      if (m.say === "cut") pairs(e).forEach(function (p) {
        if (p[2] >= 2 * BALL) return;
        var q = [p[0], p[1]].map(function (i) { return S.place(e.atoms[i].slice(1), a); });
        parts.push({ z: Math.max(q[0].z, q[1].z) - 0.01, svg: '<line x1="' + t.f2(q[0].x) + '" y1="' + t.f2(q[0].y) + '" x2="' + t.f2(q[1].x) + '" y2="' + t.f2(q[1].y) +
          '" stroke="#BE123C" stroke-width="1.6" stroke-dasharray="5 4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
