/* F6, chapter 1: a clay vessel with a long neck that points down, as a body of revolution to turn and to open. The sizes are ours. See figure.yaml. */
chbFigure("fcm-zawar-retort", (function () {
  var S = chbSpace, W = 440, H = 290, CX = 190, CY = 142, SCALE = 40, MIDDLE = 3.0, PLATE = 2.3, SECTORS = 36;
  var CLAY = [185, 120, 90], INNER = [226, 190, 168], STONE = "#8C939D", COAL = "#1F2937", FIRE = "#D9480F", METAL = "#D5DAE1", LINE = "#1a1a1a";
  // The outline: distance from the middle line and height, from the mouth to the top.
  var HALF = [[0.17, 0.35], [0.17, 1.1], [0.17, 1.8], [0.17, 2.5], [0.3, 2.75], [0.5, 2.95], [0.75, 3.25], [0.92, 3.55], [0.99, 3.9], [0.98, 4.2], [0.92, 4.6], [0.8, 4.95],
    [0.62, 5.25], [0.42, 5.45], [0.2, 5.57], [0.0, 5.6]];
  var DISH = [[0, -0.25], [0.38, -0.25], [0.62, 0.0]], CHARGE = [];

  (function () {
    var u = 77;
    function next() { u = u * 16807 % 2147483647; return u / 2147483647; }
    while (CHARGE.length < 170) {
      var p = [1.6 * next() - 0.8, 3.2 + 2 * next(), 1.6 * next() - 0.8];
      if ((p[0] * p[0] + p[2] * p[2]) / 0.64 + Math.pow((p[1] - 4.2) / 1.05, 2) < 0.95) CHARGE.push(p);
    }
  })();
  function shade(c, k) { return "rgb(" + c.map(function (u) { return Math.round(Math.max(0, Math.min(255, u * k))); }).join(",") + ")"; }
  function away(degrees, open) { return Math.abs(degrees) < open / 2; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { gone: 100 * v.open / 360, say: v.tilt <= -20 ? "under" : v.open === 0 ? "closed" : Math.abs(v.turn) > 90 ? "behind" : "inside" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, all = [], vi = t.lang === "vi";
      function at(p) { return S.place([p[0], p[1] - MIDDLE, p[2]], o, true); }
      function on(r, h, degrees) { var a = degrees * Math.PI / 180; return at([r * Math.sin(a), h, r * Math.cos(a)]); }
      function piece(corners, fill, stroke) {
        var z = 0, d = "";
        corners.forEach(function (q, i) { z += q.z / corners.length; d += (i ? "L" : "M") + t.f2(q.x) + " " + t.f2(q.y); });
        all.push({ z: z, svg: '<path d="' + d + 'Z" fill="' + fill + '" stroke="' + (stroke || fill) + '" stroke-width="0.6"/>' });
      }
      function skin(line, colour, inner, open) {
        for (var i = 0; i < line.length - 1; i++) for (var k = 0; k < SECTORS; k++) {
          var a = 360 / SECTORS * k - 180, b = a + 360 / SECTORS, c = (a + b) / 2;
          if (away(c, open)) continue;
          var p = line[i], q = line[i + 1], dr = q[0] - p[0], dh = q[1] - p[1], n = Math.hypot(dr, dh), g = c * Math.PI / 180;
          var normal = S.view([dh / n * Math.sin(g), -dr / n, dh / n * Math.cos(g)], v.turn, v.tilt);
          var light = 0.42 * normal[2] - 0.3 * normal[0] + 0.3 * normal[1];
          piece([on(p[0], p[1], a), on(p[0], p[1], b), on(q[0], q[1], b), on(q[0], q[1], a)], normal[2] >= 0 ? shade(colour, 0.7 + light) : shade(inner, 0.95 + 0.25 * light));
        }
      }
      function ball(p, r, fill, edge) {
        var q = at(p);
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(SCALE * r) + '" fill="' + fill + '"' + (edge ? ' stroke="' + LINE + '" stroke-width="0.7"' : "") + "/>" });
      }
      skin(HALF, CLAY, INNER, v.open);
      skin(DISH, CLAY, INNER, 0);
      for (var k = 0; k < SECTORS; k++) for (var r = 0; r < 3; r++) {
        var a = 10 * k - 180, r0 = 0.2 + 0.45 * r, r1 = r0 + 0.45;
        piece([on(r0, PLATE, a), on(r0, PLATE, a + 10), on(r1, PLATE, a + 10), on(r1, PLATE, a)], v.tilt >= 0 ? "#C99A80" : "#9C6B52");
      }
      CHARGE.forEach(function (p, i) {
        if (!away(Math.atan2(p[0], p[2]) * 180 / Math.PI, v.open)) ball(p, 0.085, i % 3 ? STONE : COAL);
      });
      for (var h = 3.0; h > 0.3; h -= 0.22) ball([0, h, 0], 0.05, FIRE);
      ball([0, 0.12, 0], 0.07, METAL, true);
      ball([0.16, -0.12, 0.05], 0.09, METAL, true);
      ball([-0.12, -0.13, -0.05], 0.09, METAL, true);
      var edge = at([0, PLATE, 0]).y;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><rect x="0" y="0" width="330" height="' + t.f2(edge) + '" fill="' + FIRE + '" fill-opacity="0.1"/>' +
        '<rect x="0" y="' + t.f2(edge) + '" width="330" height="' + t.f2(H - edge) + '" fill="#1D4ED8" fill-opacity="0.07"/>' + S.paint(all);
      out += '<text class="lab" x="10" y="22">' + (vi ? "phòng nóng" : "hot room") + '</text><text class="lab" x="10" y="' + (H - 12) + '">' + (vi ? "phòng mát" : "cool room") + "</text>";
      [[STONE, vi ? "quặng" : "ore"], [COAL, vi ? "than củi" : "charcoal"], [FIRE, vi ? "hơi" : "vapour"], [METAL, vi ? "kim loại" : "metal"]].forEach(function (e, i) {
        out += '<circle cx="350" cy="' + (26 + 24 * i) + '" r="6.5" fill="' + e[0] + '" stroke="' + LINE + '" stroke-width="0.7"/><text class="lab" x="364" y="' + (30 + 24 * i) + '">' + e[1] + "</text>";
      });
      return out;
    },
  };
})());
