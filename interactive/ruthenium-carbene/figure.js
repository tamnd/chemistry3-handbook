/* I3, chapter 13: a ruthenium carbene with an ideal shape, to turn, with two phosphines or one. Places in angstroms, not from a crystal. See figure.yaml. */
chbFigure("ruthenium-carbene", (function () {
  var S = chbSpace, W = 440, H = 340, METAL = ["#CBD2DA", "#1F2328"], R = 0.55, EMPTY = "#0E7490", LOST = [2.38, -0.2, 0];
  var ATOMS = [["C", 0, 1.84, 0], ["H", -0.85, 2.38, 0.35], ["Cl", 0, -0.2, 2.38], ["Cl", 0, -0.2, -2.38], ["P", -2.38, -0.2, 0], ["P", 2.38, -0.2, 0]];
  var GROUP = [1.15, 2.62, -0.45];                                 // the group R on the carbene carbon

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { count: 8 + 2 + 2 + 2 * v.phosphines, near: 3 + v.phosphines, say: v.phosphines === 2 ? "bottle" : "work" }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 45 }, atoms = ATOMS.slice(0, 4 + v.phosphines), vi = t.lang === "vi";
      var out = S.molecule({ atoms: atoms, bonds: [[0, 1, 1]] }, o, t.f2);
      function stick(p, q, a, b) {                                 // from p to q, without the first a and the last b angstroms
        var d = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]);
        var e = [a / d, 1 - b / d].map(function (s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); });
        out.push({ z: (S.place(p, o).z + S.place(q, o).z) / 2, svg: '<line class="stick" x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) +
          '" style="stroke-width:4"/>' });
      }
      function disc(p, r, s) {
        var c = S.place(p, o);
        out.push({ z: c.z, svg: '<circle class="atom" cx="' + t.f2(c.x) + '" cy="' + t.f2(c.y) + '" r="' + t.f2(r) + '" fill="' + METAL[0] + '"/><text class="symbol" x="' + t.f2(c.x) + '" y="' +
          t.f2(c.y + 6) + '" font-size="17" fill="' + METAL[1] + '" text-anchor="middle">' + s + "</text>" });
      }
      atoms.forEach(function (a) { if (a[0] !== "H") stick([0, 0, 0], a.slice(1), R, 0.36); });
      stick(ATOMS[0].slice(1), GROUP, 0.3, 0.4);
      disc([0, 0, 0], R * o.scale, "Ru");
      disc(GROUP, 17, "R");
      if (v.phosphines === 1) {
        var q = S.place(LOST, o);
        out.push({ z: q.z, svg: '<rect x="' + t.f2(q.x - 14) + '" y="' + t.f2(q.y - 14) + '" width="28" height="28" style="fill:none;stroke:' + EMPTY + ';stroke-width:2;stroke-dasharray:5 4"/>' });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + '<text class="lab" x="12" y="24">' + m.count + " electron" + (vi ? "" : "s") + "</text>";
    },
  };
})());
