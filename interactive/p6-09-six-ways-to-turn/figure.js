/* P6, chapter 9: one water molecule between its four neighbours, in its six ways; see figure.yaml. Lengths in angstroms. */
chbFigure("p6-09-six-ways-to-turn", (function () {
  var S = chbSpace, W = 420, H = 360, BOND = 0.96, FAR = 2.76, PAIRS = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]];
  var LINES = [[0, 0, 1], [-0.8165, -0.4714, -0.3333], [0, 0.9428, -0.3333], [0.8165, -0.4714, -0.3333]];
  function along(d, r) { return [r * d[0], r * d[2], -r * d[1]]; }          /* the first line is upright */
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var w = PAIRS[v.way - 1], a = LINES[w[0]], b = LINES[w[1]];
      return { first: w[0] + 1, second: w[1] + 1, angle: Math.acos(a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) * 180 / Math.PI,
        say: w[0] === 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 50 }, pieces = [], zero = S.place([0, 0, 0], o);
      function line(p, q, look) {
        return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" ' + look + "/>";
      }
      function ball(p, r, fill, z) {
        pieces.push({ z: z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + r + '" fill="' + fill + '" stroke="#1C1F26" stroke-width="1.2"/>' });
      }
      LINES.forEach(function (d, k) {
        var own = PAIRS[v.way - 1].indexOf(k) >= 0, far = S.place(along(d, FAR), o), h = S.place(along(d, own ? BOND : FAR - BOND), o);
        pieces.push({ z: (zero.z + far.z) / 2 - 0.3, svg: line(zero, far, 'stroke="#8A8F98" stroke-width="1.5" stroke-dasharray="5 4"') });
        pieces.push({ z: h.z, svg: line(own ? zero : far, h, own ? 'stroke="#1C1F26" stroke-width="6"' : 'stroke="#8A8F98" stroke-width="3"') });
        ball(h, own ? 12 : 8, own ? "#FDE68A" : "#FFFFFF", h.z + 0.05);
        pieces.push({ z: far.z, svg: '<circle cx="' + t.f2(far.x) + '" cy="' + t.f2(far.y) + '" r="15" fill="#FFFFFF" stroke="#8A8F98" stroke-width="2"/>' +
          '<text x="' + t.f2(far.x) + '" y="' + t.f2(far.y + 6) + '" text-anchor="middle" font-size="17" fill="#1C1F26">' + (k + 1) + "</text>" });
      });
      ball(zero, 20, "#E25C5C", 0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    }
  };
})());
