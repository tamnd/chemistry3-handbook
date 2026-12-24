/* O2, chapter 1: a partner above the carbon atom of methanal, with the empty cloud, from all sides. The still twin is
   figs/O2/o2-01-approach-turn.py. The lobes are drawn shapes and no calculated cloud. */
chbFigure("approach-turn", (function () {
  var S = chbSpace, W = 420, H = 260, D = Math.PI / 180, A = 105 * D, FAR = 2.3, BLUE = "#1D4ED8", GREEN = "#0F6868";
  var MOL = { atoms: [["C", 0, 0, 0], ["O", 1.205, 0, 0], ["H", -0.588, 0, -0.943], ["H", -0.588, 0, 0.943]], bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1]] };
  var BOND = [1, 0, 0], WAY = [Math.cos(A), Math.sin(A), 0];

  function seen(u, v) { var q = S.view(u, v.turn, v.tilt); return 100 * Math.hypot(q[0], q[1]); }     // u has the length 1

  // One lobe of the empty cloud: a petal from the point p to the round end q, drawn flat toward the reader.
  function petal(p, q, r, full, o, f2) {
    var a = S.place(p, o), b = S.place(q, o), dx = b.x - a.x, dy = b.y - a.y, far = Math.hypot(dx, dy), n = far > 1 ? [-dy / far, dx / far] : [1, 0], s = [], w = r * o.scale * b.f;
    var tip = far < 1.4 * w ? 1 - 1.4 * w / Math.max(far, 1) : 0;                   // a petal that points at the reader keeps its width
    for (var k = 0; k < 48; k++) {
      var c = 2 * Math.PI * k / 48, along = tip + (1 - tip) * (1 - Math.cos(c)) / 2, across = w * Math.sin(c) * (1 - Math.cos(c)) / 1.3;
      if (tip && far <= 1) s.push(f2(b.x + w * Math.cos(c)) + "," + f2(b.y + w * Math.sin(c)));
      else s.push(f2(a.x + along * dx + across * n[0]) + "," + f2(a.y + along * dy + across * n[1]));
    }
    return { z: b.z, svg: '<polygon points="' + s.join(" ") + '" fill="' + GREEN + '" fill-opacity="' + (full ? 0.33 : 0.06) + '" stroke="' + GREEN + '" stroke-width="1.2" stroke-dasharray="4 3"/>' };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var bond = seen(BOND, v), way = seen(WAY, v), a = v.turn * D, b = v.tilt * D, x = -Math.sin(a) * Math.cos(b), y = Math.sin(b);
      var say = y > 0.85 ? "above" : y < -0.85 ? "below" : x < -0.88 ? "hydrogen" : x > 0.88 ? "oxygen" : bond > 97 && way > 97 ? "edge" : "between";
      return { bond: bond, way: way, say: say };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 205, cy: 150, scale: 47 }, N = WAY.map(function (w) { return FAR * w; });
      var out = S.molecule(MOL, o, t.f2);
      out.push(petal([0, 0.2, 0], [-0.25, 1.25, 0], 0.42, true, o, t.f2), petal([0, -0.2, 0], [-0.25, -1.25, 0], 0.42, false, o, t.f2));
      var a = S.place(N.map(function (w) { return 0.18 * w; }), o), b = S.place(N.map(function (w) { return 0.84 * w; }), o), n = S.place(N, o), c = S.place([0, 0, 0], o);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + BLUE + '" stroke-width="1.6" stroke-dasharray="2 3"/>' });
      var r = 16 * n.f, dx = c.x - n.x, dy = c.y - n.y, far = Math.hypot(dx, dy), dots = "";
      if (far > 1.6 * r) {
        [-1, 1].forEach(function (s) {
          dots += '<circle r="2" fill="' + BLUE + '" cx="' + t.f2(n.x + 1.35 * r * dx / far - 4 * s * dy / far) + '" cy="' + t.f2(n.y + 1.35 * r * dy / far + 4 * s * dx / far) + '"/>';
        });
      }
      out.push({ z: n.z, svg: '<circle cx="' + t.f2(n.x) + '" cy="' + t.f2(n.y) + '" r="' + t.f2(r) + '" fill="#FFFFFF" stroke="' + BLUE + '" stroke-width="1.8"/>' +
        '<text x="' + t.f2(n.x) + '" y="' + t.f2(n.y + 5) + '" text-anchor="middle" fill="' + BLUE + '" style="font-size:14px">Nu</text>' + dots });
      var arc = "";
      if (m.say === "edge") {
        for (var k = 0; k <= 24; k++) { var p = S.place([0.95 * Math.cos(A * k / 24), 0.95 * Math.sin(A * k / 24), 0], o); arc += (k ? "L" : "M") + t.f2(p.x) + " " + t.f2(p.y); }
        var w = S.place([0.95, 0.95, 0], o);
        arc = '<path d="' + arc + '" fill="none" stroke="currentColor" stroke-width="1.2"/><text class="lab" x="' + t.f2(w.x) + '" y="' + t.f2(w.y) + '" text-anchor="middle" style="font-size:14px">105°</text>';
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + arc;
    },
  };
})());
