/* O3, chapter 12: a neighbour behind the carbon atom and one beside it, to turn; see figure.yaml. */
chbFigure("neighbour-turn", (function () {
  var S = chbSpace, W = 440, H = 250, RED = "#BE123C";
  var BONDS = [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 10, 1], [9, 4, 1], [0, 11, 1], [0, 12, 1], [0, 13, 1], [4, 14, 1], [5, 15, 1], [5, 16, 1], [6, 17, 1], [6, 18, 1], [7, 19, 1], [7, 20, 1], [8, 21, 1], [8, 22, 1], [9, 23, 1]];
  var LEFT = { bonds: BONDS, atoms: [
      ["C", -3.98, 0.67, -1.49], ["C", -2.57, 0.56, -0.98], ["O", -2.14, 1.14, 0.0], ["O", -1.85, -0.28, -1.74], ["C", -0.45, -0.47, -1.4], ["C",
      -0.19, -1.98, -1.62], ["C", -0.79, -2.82, -0.49], ["C", -0.23, -2.4, 0.87], ["C", -0.44, -0.91, 1.15], ["C", 0.0, 0.0, 0.0], ["Br", 2.02, 0.0,
      0.0], ["H", -4.53, 1.4, -0.89], ["H", -4.47, -0.3, -1.41], ["H", -3.97, 1.01, -2.53], ["H", 0.11, 0.08, -2.17], ["H", -0.64, -2.3, -2.56], ["H",
      0.88, -2.18, -1.69], ["H", -0.57, -3.87, -0.67], ["H", -1.88, -2.72, -0.49], ["H", -0.72, -2.99, 1.66], ["H", 0.83, -2.65, 0.92], ["H", -1.5,
      -0.76, 1.36], ["H", 0.09, -0.65, 2.08], ["H", -0.12, 1.06, 0.21]] };
  var RIGHT = { bonds: BONDS, atoms: [
      ["C", 0.54, 3.77, -1.85], ["C", 0.04, 2.53, -1.18], ["O", -0.25, 2.41, 0.0], ["O", -0.04, 1.49, -2.04], ["C", -0.56, 0.3, -1.41], ["C", -0.34,
      -0.84, -2.42], ["C", -0.87, -2.17, -1.9], ["C", -0.25, -2.52, -0.56], ["C", -0.45, -1.41, 0.47], ["C", 0.0, 0.0, 0.0], ["Br", 1.98, 0.0, 0.0],
      ["H", 0.52, 4.6, -1.13], ["H", -0.1, 4.02, -2.69], ["H", 1.57, 3.62, -2.18], ["H", -1.64, 0.45, -1.32], ["H", -0.84, -0.59, -3.36], ["H", 0.72,
      -0.92, -2.67], ["H", -0.65, -2.96, -2.63], ["H", -1.96, -2.12, -1.8], ["H", 0.82, -2.73, -0.69], ["H", -0.7, -3.45, -0.18], ["H", -1.52, -1.35,
      0.7], ["H", 0.05, -1.68, 1.4], ["H", -0.3, 0.64, 0.83]] };

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.acos(Math.min(1, Math.abs(S.view([0, 0, 1], v.turn, v.tilt)[2]))) * 180 / Math.PI;
      return { away: a, say: a <= 20 ? "flat" : a >= 70 ? "edge" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function one(mol, cx, name, angle) {
        var far = 0, heavy = mol.atoms;
        heavy.forEach(function (a) { var q = S.view([a[1], a[2], a[3]], v.turn, v.tilt); far = Math.max(far, Math.abs(q[0]) + 0.4, Math.abs(q[1]) + 0.4); });
        var mid = [0, 1].map(function (k) {
          var q = heavy.map(function (a) { return S.view([a[1], a[2], a[3]], v.turn, v.tilt)[k]; });
          return (Math.min.apply(null, q) + Math.max.apply(null, q)) / 2;
        });
        var o = { turn: v.turn, tilt: v.tilt, cx: cx - 21 * mid[0], cy: 120 + 21 * mid[1], scale: 21 };
        var p = S.place(mol.atoms[2].slice(1), o), q = S.place(mol.atoms[9].slice(1), o);
        var pieces = S.molecule(mol, o, t.f2);
        pieces.push({ z: Math.min(p.z, q.z) - 0.01, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) +
          '" stroke="' + RED + '" stroke-width="2" stroke-dasharray="4 3"/>' });
        out.push(S.paint(pieces));
        out.push('<text class="lab" x="' + cx + '" y="16" text-anchor="middle">' + name + "</text>");
        out.push('<text class="lab" x="' + cx + '" y="242" text-anchor="middle">' + (vi ? "góc O, C, Br: " : "angle O, C, Br: ") + angle + "°</text>");
      }
      one(LEFT, 112, vi ? "ở hai phía của vòng" : "on opposite sides of the ring", 152);
      one(RIGHT, 328, vi ? "ở cùng một phía" : "on the same side", 96);
      return out.join("");
    },
  };
})());
