/* I1, chapter 10: hydrogen peroxide in a book, to turn and to open. Places in pm. See figure.yaml. */
chbFigure("turn-the-book", (function () {
  var S = chbSpace, W = 440, H = 320, GREY = "#6B7280", OO = 145.2, OH = 96.2, RAD = Math.PI / 180, OUT = OH * Math.sin(100 * RAD), UP = -OH * Math.cos(100 * RAD);
  var PAGE = [["#8FB6D9", -1], ["#E0C27A", 1]], TALL = 118, WIDE = 165;
  function across(side, wide, angle) { return [side * wide * Math.sin(angle / 2 * RAD), wide * Math.cos(angle / 2 * RAD)]; }
  function atoms(angle) {
    var l = across(-1, OUT, angle), r = across(1, OUT, angle);
    return [[l[0], -OO / 2 - UP, l[1]], [0, -OO / 2, 0], [0, OO / 2, 0], [r[0], OO / 2 + UP, r[1]]];
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = atoms(v.angle);
      return { d: Math.hypot(p[0][0] - p[3][0], p[0][1] - p[3][1], p[0][2] - p[3][2]), say: v.angle < 20 ? "shut" : v.angle > 160 ? "flat" : v.angle > 108 && v.angle < 120 ? "real" : "other" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 100 }, parts = [], names = ["H", "O", "O", "H"];
      function put(p) { return S.place([p[0] / 145, p[1] / 145, (p[2] - 45) / 145], o); }
      var at = atoms(v.angle).map(put);
      PAGE.forEach(function (g) {
        var e = across(g[1], WIDE, v.angle), list = [[0, -TALL, 0], [e[0], -TALL, e[1]], [e[0], TALL, e[1]], [0, TALL, 0]].map(put);
        parts.push({ z: (list[1].z + list[2].z) / 2 - 0.4, svg: '<polygon points="' + list.map(function (p) { return t.f2(p.x) + "," + t.f2(p.y); }).join(" ") + '" fill="' + g[0] + '" fill-opacity="0.38" stroke="#1a1a1a" stroke-width="0.8"/>' });
      });
      // a stick ends at the ball, a part of the bond from its middle
      [[0, 1, 0.18, 0.28], [1, 2, 0.19, 0.19], [2, 3, 0.28, 0.18]].forEach(function (b) {
        var u = at[b[0]], w = at[b[1]], p = { x: u.x + b[2] * (w.x - u.x), y: u.y + b[2] * (w.y - u.y) }, q = { x: w.x - b[3] * (w.x - u.x), y: w.y - b[3] * (w.y - u.y) };
        parts.push({ z: (u.z + w.z) / 2 + 0.2, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" style="stroke-width:5;stroke:' + GREY + '"/>' });
      });
      at.forEach(function (p, i) {
        var o2 = names[i] === "O";
        parts.push({ z: p.z + 0.3, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2((o2 ? 20 : 13) * p.f) + '" fill="' + (o2 ? "#C30503" : "#F4F4F4") + '" stroke="#1a1a1a" stroke-width="0.8"/>' +
          '<text x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 5) + '" text-anchor="middle" style="font-size:14px;fill:' + (o2 ? "#ffffff" : "#1a1a1a") + '">' + names[i] + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    }
  };
})());
