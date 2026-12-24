/* A2, chapter 4: the ring of six of the ion of butanal, before the jump, after it and after the break. See figure.yaml. */
chbFigure("mclafferty-in-space", (function () {
  var S = chbSpace, W = 460, H = 330, LOST = "#BE123C", ION = "#B45309";
  /* the places in angstroms: carbon 4, 3, 2, 1, oxygen, the hydrogen atom that jumps, and the other hydrogen atoms */
  var AT = [["C", 1.43, 0.53, -0.2], ["C", 1, -0.8, 0.41], ["C", -0.26, -1.35, -0.24], ["C", -1.44, -0.4, -0.11], ["O", -1.33, 0.77, 0.23], ["H", 0.6, 1.25, -0.09],
    ["H", 1.66, 0.42, -1.26], ["H", 2.31, 0.93, 0.32], ["H", 0.84, -0.67, 1.48], ["H", 1.82, -1.53, 0.29], ["H", -0.11, -1.55, -1.3], ["H", -0.54, -2.29, 0.25], ["H", -2.41, -0.83, -0.4]];
  var FAR = [0, 1, 6, 7, 8, 9], AWAY = [1.15, -0.1, 0], SAYS = ["before", "jump", "apart"];
  var REST = [[2, 3, 1], [3, 4, 2], [0, 6, 1], [0, 7, 1], [1, 8, 1], [1, 9, 1], [2, 10, 1], [2, 11, 1], [3, 12, 1]];
  function far(a, b) { return Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]); }
  function atoms(step) {
    var o = AT[4], h = AT[5], s = step ? 0.97 / far(o, h) : 1;
    return AT.map(function (a, i) {
      if (i === 5) return ["H", o[1] + s * (h[1] - o[1]), o[2] + s * (h[2] - o[2]), o[3] + s * (h[3] - o[3])];
      return step === 2 && FAR.indexOf(i) >= 0 ? [a[0], a[1] + AWAY[0], a[2] + AWAY[1], a[3] + AWAY[2]] : a;
    });
  }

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
    model: function (v) { var a = atoms(v.step); return { oh: 100 * far(a[4], a[5]), mass: v.step === 2 ? 44 : 72, say: SAYS[v.step] }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2 - (v.step === 2 ? 32 : 0), cy: H / 2 - 2, scale: 58 }, at = atoms(v.step), vi = t.lang === "vi";
      var bonds = REST.concat([[0, 1, v.step === 2 ? 2 : 1], v.step ? [4, 5, 1] : [0, 5, 1]], v.step === 2 ? [] : [[1, 2, 1]]);
      o.scale *= fit(at.map(function (a) { return a.slice(1).concat(a[0] === "H" ? 0.27 : 0.5); }), o, [o.cx - 2, W - 2 - o.cx, o.cy - 2, H - 2 - o.cy]);
      function put(i) { return S.place(at[i].slice(1), o); }
      var parts = S.molecule({ atoms: at, bonds: bonds }, o, t.f2);
      (v.step === 2 ? [] : v.step ? [[0, 5]] : [[4, 5]]).forEach(function (b) {
        var p = put(b[0]), q = put(b[1]);
        parts.push({ z: Math.min(p.z, q.z) - 0.4, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" style="stroke:' + LOST + ';stroke-width:2.4;stroke-dasharray:5 4"/>' });
      });
      [3, 2, 1, 0].forEach(function (i, k) {                           // the numbers of the carbon atoms, below and to the right of the balls
        var p = put(i);
        parts.push({ z: p.z + 0.05, svg: '<text class="lab" x="' + t.f2(p.x + 20 * p.f) + '" y="' + t.f2(p.y + 25 * p.f) + '" style="font-size:14px;font-weight:bold">' + (k + 1) + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + (v.step === 2 ?
        '<text class="lab" x="24" y="318" style="fill:color-mix(in srgb, ' + ION + ' 78%, var(--ink, #1a1a1a))">' + (vi ? "44, ion" : "44, the ion") + '</text><text class="lab" text-anchor="end" x="436" y="318" style="fill:color-mix(in srgb, ' + LOST + ' 78%, var(--ink, #1a1a1a))">' + (vi ? "28, ethene" : "28, ethene") + "</text>" : "");
    }
  };
})());
