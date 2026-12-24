/* O1, chapter 4: ammonia and chloromethane in space, with a full drop at nitrogen and an empty one behind carbon. The reader turns the picture. */
chbFigure("pair-to-place-turn", (function () {
  var S = chbSpace, W = 420, H = 220, APART = 2.9, RICH = "#BE123C", POOR = "#1D4ED8";
  // The records have the axis on y. Here it lies on x, with the first atom at x0.
  function along(x0, atoms, bonds) {
    var y0 = atoms[0][2];
    return { atoms: atoms.map(function (a) { return [a[0], a[2] - y0 + x0, -a[1], a[3]]; }), bonds: bonds };
  }
  var N = along(-APART / 2 - 0.5, [["N", 0, 0, 0], ["H", -0.9377, -0.3816, 0], ["H", 0.4689, -0.3816, 0.8121], ["H", 0.4689, -0.3816, -0.8121]],
    [[0, 1, 1], [0, 2, 1], [0, 3, 1]]);
  var C = along(APART / 2 - 0.5, [["C", 0, -1.1282, 0], ["Cl", 0, 0.6572, 0], ["H", 1.0357, -1.4679, 0], ["H", -0.5179, -1.4679, 0.8969],
    ["H", -0.5179, -1.4679, -0.8969]], [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]]);
  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, radius]; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), r = o.scale * p.f * a[3], x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, room[0] / Math.max(r - x, 1), room[1] / Math.max(r + x, 1), room[2] / Math.max(r - y, 1), room[3] / Math.max(r + y, 1));
    }, 1);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var r = Math.PI / 180, a = Math.acos(Math.abs(Math.sin(v.turn * r) * Math.cos(v.tilt * r))) / r;
      return { angle: a, say: a < 8 ? "along" : a < 50 ? "between" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 98, scale: 50 }, vi = t.lang === "vi";
      o.scale *= fit(N.atoms.concat(C.atoms).map(function (a) { return a.slice(1).concat(a[0] === "H" ? 0.25 : 0.36); }), o, [208, 208, 95, 100]);
      var full = S.lobe([N.atoms[0][1], 0, 0], [1, 0, 0], o, t.f2), empty = S.lobe([C.atoms[0][1], 0, 0], [-1, 0, 0], o, t.f2);
      full.svg = full.svg.replace('class="lobe plus"', 'class="lobe" style="fill:' + RICH + ';fill-opacity:.35"');
      empty.svg = empty.svg.replace(/<circle[^>]*>/g, "").replace('class="lobe plus"', 'class="lobe" style="fill:' + POOR + ";fill-opacity:.12;stroke:" + POOR + ';stroke-dasharray:4 3"');
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint([full, empty].concat(S.molecule(N, o, t.f2), S.molecule(C, o, t.f2))) +
        '<text class="lab" style="stroke:none;font-size:12px;fill:' + RICH + '" x="130" y="211" text-anchor="middle">' + (vi ? "đầy: 2 electron" : "full: 2 electrons") + "</text>" +
        '<text class="lab" style="stroke:none;font-size:12px;fill:' + POOR + '" x="290" y="211" text-anchor="middle">' + (vi ? "trống" : "empty") + "</text>";
    },
  };
})());
