/* O3, chapter 4: the methoxide ion and the water molecules round its oxygen atom. See figure.yaml. The same places as `methoxide` and `water_to_minus` of
   figs/O3/_o3_04.py. */
chbFigure("solvent-shell-turn", (function () {
  var S = chbSpace, W = 440, H = 300, SCALE = 40, OH = 0.958, HOH = 104.5 * Math.PI / 180, FAR = 1.7, BLUE = "#1D4ED8", RED = "#BE123C";
  var HEAT = [100, 80.3, 61.9, 46.0], BALL = { H: 0.25, C: 0.36, O: 0.36 };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function add(p, s, q) { return [p[0] + s * q[0], p[1] + s * q[1], p[2] + s * q[2]]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var n = Math.hypot(a[0], a[1], a[2]); return [a[0] / n, a[1] / n, a[2] / n]; }
  function water(u, spin) {
    var a = unit(cross(u, Math.abs(u[2]) < 0.9 ? [0, 0, 1] : [0, 1, 0])), b = cross(u, a), s = spin * Math.PI / 180;
    var side = add([Math.cos(s) * a[0], Math.cos(s) * a[1], Math.cos(s) * a[2]], Math.sin(s), b), h = add([0, 0, 0], FAR, u), o = add(h, OH, u);
    return { u: u, atoms: [["O", o], ["H", h], ["H", add(add(o, -OH * Math.cos(HOH), u), OH * Math.sin(HOH), side)]], bonds: [[0, 1], [0, 2]] };
  }
  var ION = { atoms: [["C", [0, -1.36, 0]], ["O", [0, 0, 0]]], bonds: [[0, 1]] };
  [90, 210, 330].forEach(function (d, k) {
    d *= Math.PI / 180;
    ION.atoms.push(["H", [1.03 * Math.cos(d), -1.78, 1.03 * Math.sin(d)]]);
    ION.bonds.push([0, k + 2]);
  });
  var UP = 70 * Math.PI / 180, SHELL = [90, 210, 330].map(function (d, k) {
    d *= Math.PI / 180;
    return water([Math.sin(UP) * Math.sin(d), Math.cos(UP), Math.sin(UP) * Math.cos(d)], 60 + 70 * k);
  }).concat([water([0, 1, 0], 45)]);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var sum = 0;
      for (var k = 0; k < v.n; k++) sum += HEAT[k];
      return { last: v.n ? HEAT[v.n - 1] : 0, sum: sum, say: ["bare", "some", "some", "three", "four"][v.n] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 142, scale: SCALE }, pieces = [];
      [ION].concat(SHELL.slice(0, v.n)).forEach(function (mol) {
        mol.bonds.forEach(function (b) {
          var p = mol.atoms[b[0]], q = mol.atoms[b[1]], d = add(q[1], -1, p[1]), n = Math.hypot(d[0], d[1], d[2]);
          var a = S.place(add(p[1], BALL[p[0]] * 0.9 / n, d), o), e = S.place(add(q[1], -BALL[q[0]] * 0.9 / n, d), o);
          pieces.push({ z: (a.z + e.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(e.x) + '" y2="' + t.f2(e.y) + '"/>' });
        });
        mol.atoms.forEach(function (a) {
          var q = S.place(a[1], o), r = SCALE * BALL[a[0]] * q.f, c = S.COLOURS[a[0]];
          pieces.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r) + '" fill="' + c[0] + '"/><text class="symbol" x="' + t.f2(q.x) +
            '" y="' + t.f2(q.y + 0.4 * r) + '" font-size="' + t.f2(1.15 * r) + '" fill="' + c[1] + '" text-anchor="middle">' + a[0] + "</text>" });
        });
        if (mol.u) {
          var a = S.place(add([0, 0, 0], 0.36, mol.u), o), e = S.place(add([0, 0, 0], 1.45, mol.u), o);
          pieces.push({ z: (a.z + e.z) / 2, svg: '<line stroke-width="1.8" stroke-dasharray="4 3" ' + ink("stroke", BLUE) + ' x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(e.x) + '" y2="' +
            t.f2(e.y) + '"/>' });
        }
      });
      // The sign of the charge stays beside the atom and in front of all balls, at a place that turns with nothing.
      var c = S.place([0, 0, 0], o), x = c.x + 15, y = c.y - 15;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) +
        '<circle class="bg" r="7" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/><circle r="7" fill="none" stroke-width="1.6" ' + ink("stroke", RED) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) +
        '"/><line stroke-width="1.6" ' + ink("stroke", RED) + ' x1="' + t.f2(x - 4) + '" x2="' + t.f2(x + 4) + '" y1="' + t.f2(y) + '" y2="' + t.f2(y) + '"/>' +
        '<text class="lab" x="' + W / 2 + '" y="292" text-anchor="middle">' + (t.lang === "vi" ? "mô hình dựng bằng tay" : "a model built by hand") + "</text>";
    },
  };
})());
