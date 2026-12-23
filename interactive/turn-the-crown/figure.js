/* I1, chapter 10: the ring S8, to turn. Places in pm. See figure.yaml. */
chbFigure("turn-the-crown", (function () {
  var S = chbSpace, W = 440, H = 300, MARK = "#0F6868", GREY = "#6B7280", BOND = 205.9, ANGLE = 107.9, RAD = Math.PI / 180;
  // from an atom to the next but one, then the circle round the ring, then half the height of the crown
  var across = 2 * BOND * Math.sin(ANGLE / 2 * RAD), R = across / Math.SQRT2, side = 2 * R * Math.sin(Math.PI / 8), h = Math.sqrt(BOND * BOND - side * side) / 2;
  var atoms = [0, 1, 2, 3, 4, 5, 6, 7].map(function (i) { return [R * Math.cos(Math.PI * i / 4), i % 2 ? -h : h, R * Math.sin(Math.PI * i / 4)]; });
  // the marked atoms, and the pair between which the distance is measured
  var MARKED = [[0, 1], [0, 2, 4, 6], [0, 1, 2, 3]], PAIR = [[0, 1], [0, 2], [0, 3]], NAME = ["ring", "squares", "twist"];
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { d: far(atoms[PAIR[v.show][0]], atoms[PAIR[v.show][1]]), say: NAME[v.show] }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 105 }, parts = [];
      var at = atoms.map(function (p) { return S.place([p[0] / 250, p[1] / 250, p[2] / 250], o); });
      function stick(i, j, on, dash) {
        // a stick ends at the ball, 0.16 of the bond from its middle
        var a = at[i], b = at[j], k = dash ? 0 : 0.16, p = { x: a.x + k * (b.x - a.x), y: a.y + k * (b.y - a.y), z: a.z }, q = { x: b.x - k * (b.x - a.x), y: b.y - k * (b.y - a.y), z: b.z };
        parts.push({ z: (p.z + q.z) / 2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" style="stroke-width:' + (on ? 5 : 3.4) +
          ";stroke:" + (on ? MARK : GREY) + (dash ? ";stroke-dasharray:6 5;stroke-width:2.2" : "") + '"/>' });
      }
      at.forEach(function (p, i) {
        var on = MARKED[v.show].indexOf(i) >= 0;
        stick(i, (i + 1) % 8, v.show === 0 && i === 0 || v.show === 2 && i < 3, false);
        if (v.show === 1 && i % 2 === 0) stick(i, (i + 2) % 8, true, true);
        parts.push({ z: p.z + 0.001, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(15 * p.f) + '" fill="#E6C62F" stroke="' + (on ? MARK : "#1a1a1a") + '" stroke-width="' + (on ? 4 : 0.8) + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
