/* F6, chapter 5: three rooms, one inside the other, as bodies of revolution to turn and to open. The sizes are ours. See figure.yaml. */
chbFigure("tpo-ice-machine", (function () {
  var S = chbSpace, W = 440, H = 310, CX = 165, CY = 158, SCALE = 46, MIDDLE = 2.5, SECTORS = 36;
  var TIN = [168, 176, 187], PALE = [214, 220, 228], WIRE = "#1F2937", BLUE = "#8CC3E6", GREY = "#8E8E8E", WOOD = "#7C5A3A", LINE = "#1a1a1a";
  // Outlines: distance from the middle line and height. The outer wall, the inner wall with its pipe, and the cage.
  var OUTER = [[1.7, 4.6], [1.7, 3.8], [1.7, 3.0], [1.7, 2.2], [1.15, 1.65], [0.6, 1.1], [0.2, 0.75]];
  var INNER = [[1.05, 4.6], [1.05, 3.8], [1.05, 3.1], [1.05, 2.5], [0.6, 2.05], [0.14, 1.6], [0.14, 1.0], [0.14, 0.3]];
  var CAGE = 0.45, LOW = 2.75, TOP = 4.6, LUMPS = [];

  (function () {
    var u = 1783;
    function next() { u = u * 16807 % 2147483647; return u / 2147483647; }
    function pour(count, near, far, foot, inner) {
      for (var i = 0; i < count; i++) {
        var a = 2 * Math.PI * next(), r = Math.sqrt(near * near + (far * far - near * near) * next()), h = foot + (4.45 - foot) * next();
        LUMPS.push({ p: [r * Math.sin(a), h, r * Math.cos(a)], inner: inner });
      }
    }
    pour(420, 1.17, 1.58, 2.3, false);
    pour(260, 0.58, 0.93, 2.6, true);
  })();
  function shade(c, k) { return "rgb(" + c.map(function (u) { return Math.round(Math.max(0, Math.min(255, u * k))); }).join(",") + ")"; }
  function away(degrees, open) { return Math.abs(degrees) < open / 2; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { gone: 100 * v.open / 360, say: v.tilt >= 60 ? "top" : v.open === 0 ? "closed" : Math.abs(v.turn) > 90 ? "behind" : "inside" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, all = [], vi = t.lang === "vi";
      function at(p) { return S.place([p[0], p[1] - MIDDLE, p[2]], o, true); }
      function on(r, h, degrees) { var a = degrees * Math.PI / 180; return at([r * Math.sin(a), h, r * Math.cos(a)]); }
      function piece(corners, fill) {
        var z = 0, d = "";
        corners.forEach(function (q, i) { z += q.z / corners.length; d += (i ? "L" : "M") + t.f2(q.x) + " " + t.f2(q.y); });
        all.push({ z: z, svg: '<path d="' + d + 'Z" fill="' + fill + '" stroke="' + fill + '" stroke-width="0.6"/>' });
      }
      function skin(line) {
        for (var i = 0; i < line.length - 1; i++) for (var k = 0; k < SECTORS; k++) {
          var a = 360 / SECTORS * k - 180, b = a + 360 / SECTORS, c = (a + b) / 2;
          if (away(c, v.open)) continue;
          var p = line[i], q = line[i + 1], dr = q[0] - p[0], dh = q[1] - p[1], n = Math.hypot(dr, dh), g = c * Math.PI / 180;
          var normal = S.view([-dh / n * Math.sin(g), dr / n, -dh / n * Math.cos(g)], v.turn, v.tilt);
          var light = 0.42 * normal[2] - 0.3 * normal[0] + 0.3 * normal[1];
          piece([on(p[0], p[1], a), on(p[0], p[1], b), on(q[0], q[1], b), on(q[0], q[1], a)], normal[2] >= 0 ? shade(TIN, 0.7 + light) : shade(PALE, 0.9 + 0.2 * light));
        }
      }
      function ball(p, r, fill) {
        var q = at(p);
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(SCALE * r) + '" fill="' + fill + '" stroke="' + LINE + '" stroke-width="0.35"/>' });
      }
      function rod(p, q, colour, width) {
        var a = at(p), b = at(q);
        all.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + colour + '" stroke-width="' + width + '" stroke-linecap="round"/>' });
      }
      function turn(r, h, degrees) { var a = degrees * Math.PI / 180; return [r * Math.sin(a), h, r * Math.cos(a)]; }
      skin(OUTER);
      skin(INNER);
      LUMPS.forEach(function (e) {
        if (!away(Math.atan2(e.p[0], e.p[2]) * 180 / Math.PI, v.open)) ball(e.p, 0.1, e.inner ? BLUE : GREY);
      });
      var k, h;
      for (k = 0; k < 18; k++) {                                   // the wires of the cage: nothing of them is cut
        for (h = 0; h < 6; h++) rod(turn(CAGE, LOW + (TOP - LOW) * h / 6, 20 * k), turn(CAGE, LOW + (TOP - LOW) * (h + 1) / 6, 20 * k), WIRE, 0.7);
        for (h = 0; h <= 6; h++) rod(turn(CAGE, LOW + (TOP - LOW) * h / 6, 20 * k), turn(CAGE, LOW + (TOP - LOW) * h / 6, 20 * k + 20), WIRE, 0.7);
      }
      for (k = -1; k < 2; k++) if (!away(60 + 120 * k, v.open)) for (h = 0; h < 4; h++) rod(turn(1.45 + 0.13 * h, 2.0 - 0.5 * h, 60 + 120 * k), turn(1.58 + 0.13 * h, 1.5 - 0.5 * h, 60 + 120 * k), WOOD, 5);
      rod(turn(0.75, 1.25, 130), turn(1.35, 1.0, 130), shade(TIN, 0.75), 4.5);            // the tap of the outer ice
      rod(turn(1.35, 1.0, 130), turn(1.35, 0.75, 130), shade(TIN, 0.75), 4.5);
      rod([-0.28, 0.55, 0], [0.28, 0.55, 0], LINE, 2.6);                                  // the tap of the inner ice
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[WIRE, vi ? "cái lồng" : "cage"], [BLUE, vi ? "băng trong" : "inner ice"], [GREY, vi ? "băng ngoài" : "outer ice"], [shade(TIN, 0.85), vi ? "thành bình" : "wall"], [WOOD, vi ? "chân" : "leg"]].forEach(function (e, i) {
        out += '<circle cx="330" cy="' + (26 + 24 * i) + '" r="6.5" fill="' + e[0] + '" stroke="' + LINE + '" stroke-width="0.7"/><text class="lab" x="344" y="' + (30 + 24 * i) + '">' + e[1] + "</text>";
      });
      return out;
    },
  };
})());
