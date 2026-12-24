/* I2, chapter 2: the ion [Ni(en)3]2+ from the record 2300357. The reader turns it and measures in the ligand that is in colour. See figure.yaml. */
chbFigure("en-bites-nickel", (function () {
  var S = chbSpace, W = 440, H = 330, SCALE = 42, O = [0, 0, 0];                          // pixels for one angstrom
  var NI = ["#50D050", "#1F2328"];
  // N, C, C, N of each ligand in angstroms, with nickel at the origin; the first ligand is the one in colour
  var RINGS = [
    [[1.00286, 1.48223, -1.15856], [2.40685, 1.51571, -0.73008], [2.51607, 1.32654, 0.73008], [1.78508, 0.12739, 1.15856]],
    [[-1.00286, 1.48223, 1.15856], [-2.40685, 1.51571, 0.73008], [-2.51607, 1.32654, -0.73008], [-1.78508, 0.12739, -1.15856]],
    [[-0.78222, -1.60962, 1.15856], [-0.10921, -2.84225, 0.73008], [0.10921, -2.84225, -0.73008], [0.78222, -1.60962, -1.15856]]];
  var A = RINGS[0][0], B = RINGS[0][3];
  var ASK = { 1: [O, A], 2: [A, B], 3: [A, O, B], 4: [O, RINGS[0][1]] };

  function apart(p, q) { return 100 * Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }      // in picometres
  function corner(p, o, q) {
    var a = apart(p, o), b = apart(q, o), c = apart(p, q);
    return Math.acos((a * a + b * b - c * c) / 2 / a / b) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = ASK[v.ask];
      return { value: Math.round(10 * (v.ask === 3 ? corner(a[0], a[1], a[2]) : apart(a[0], a[1]))) / 10, say: ["bond", "hands", "bite", "carbon"][v.ask - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 172, scale: SCALE }, out = [], a = ASK[v.ask], pts;
      function ball(p, r, colour, word, pale) {
        var q = S.place(p, o), px = r * SCALE * q.f;
        out.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(px) + '" fill="' + colour[0] +
          '" fill-opacity="' + (pale ? 0.45 : 1) + '"/><text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.36 * px * 1.1) + '" font-size="' +
          t.f2(1.1 * px) + '" fill="' + (pale ? "#1F2328" : colour[1]) + '" text-anchor="middle">' + word + "</text>" });
      }
      function stick(p, q, rp, rq) {
        var d = apart(p, q) / 100, e = [rp / d, 1 - rq / d].map(function (s) {
          return S.place([0, 1, 2].map(function (k) { return p[k] + s * (q[k] - p[k]); }), o);
        });
        out.push({ z: (S.place(p, o).z + S.place(q, o).z) / 2, svg: S.line([e[0].x, e[0].y], [e[1].x, e[1].y], "stick", t.f2) });
      }
      RINGS.forEach(function (r, i) {
        r.forEach(function (p, k) {
          ball(p, k % 3 ? 0.27 : 0.32, S.COLOURS[k % 3 ? "C" : "N"], k % 3 ? "C" : "N", i > 0);
          if (k) { stick(r[k - 1], p, (k - 1) % 3 ? 0.27 : 0.32, k % 3 ? 0.27 : 0.32); }
          if (k % 3 === 0) { stick(O, p, 0.42, 0.32); }
        });
      });
      ball(O, 0.42, NI, "Ni");
      pts = a.map(function (p) { var q = S.place(p, o); return t.f2(q.x) + "," + t.f2(q.y); }).join(" ");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<polyline points="' + pts + '" fill="none" stroke="#EA580C" stroke-width="3" stroke-dasharray="7 5"/>' +
        '<text class="lab" x="12" y="22">' + ["Ni, N", "N, N", "N, Ni, N", "Ni, C"][v.ask - 1] + ": " +
        (v.ask === 3 ? t.num(m.value, 1) + "°" : t.num(m.value, 1) + " pm") + "</text>";
    },
  };
})());
