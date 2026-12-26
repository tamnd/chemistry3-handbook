/* I2, chapter 1: one cobalt atom in the crystal of [Co(NH3)6]Cl3 and what stands round it. The distances are from the record 2106540, the
   directions are ideal. The reader turns
   the crystal and lets a sphere grow round the cobalt. See figure.yaml. */
chbFigure("luteo-in-space", (function () {
  var S = chbSpace, W = 440, H = 330, CX = 220, CY = 165, SCALE = 25;      // pixels for one angstrom
  var CO = ["#CBD2DA", "#1F2328"];
  // Three axes at right angles, one upright. A nitrogen stands on an axis, a chlorine half way between two axes, each at its measured
  // distance in angstroms; for each one the opposite place is an atom too.
  var UP = [0, 1, 0], IN = [0.59, 0, 0.8074], OUT = [0.8074, 0, -0.59];
  var HALF = [["N", 1.955, UP], ["N", 1.959, IN], ["N", 1.983, OUT], ["Cl", 4.314, IN, OUT, 1], ["Cl", 4.435, OUT, IN, -1],
    ["Cl", 4.608, IN, UP, -1], ["Cl", 4.608, IN, UP, 1], ["Cl", 4.613, OUT, UP, -1], ["Cl", 4.613, OUT, UP, 1]];
  var ATOMS = [];
  HALF.forEach(function (h) {
    var w = [0, 1, 2].map(function (k) { return h[2][k] + (h[3] ? h[4] * h[3][k] : 0); }), n = h[1] / Math.sqrt(w[0] * w[0] + w[1] * w[1] + w[2] * w[2]);
    ATOMS.push([h[0], n * w[0], n * w[1], n * w[2]], [h[0], -n * w[0], -n * w[1], -n * w[2]]);
  });

  function far(a) { return 100 * Math.sqrt(a[1] * a[1] + a[2] * a[2] + a[3] * a[3]); }      // in picometres

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = { N: 0, Cl: 0 };
      ATOMS.forEach(function (a) { if (far(a) <= v.reach) n[a[0]] += 1; });
      return { nitrogen: n.N, chlorine: n.Cl, say: n.Cl ? "outer" : n.N ? "six" : "none" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, out = [], vi = t.lang === "vi";
      function ball(p, r, colour, word) {
        var a = S.place(p, o), px = r * SCALE * a.f, f = Math.max(9, 1.05 * px);
        out.push({ z: a.z, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(px) + '" fill="' + colour[0] + '"/>' +
          '<text class="symbol" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.36 * f) + '" font-size="' + t.f2(f) + '" fill="' + colour[1] +
          '" text-anchor="middle">' + word + "</text>" });
      }
      ATOMS.forEach(function (a) {
        var p = [a[1], a[2], a[3]], q = S.place(p, o);
        if (far(a) > v.reach) {                                    // outside the sphere: an empty ring
          out.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(0.36 * SCALE * q.f) +
            '" fill="none" stroke="#8A94A3" stroke-width="1" stroke-dasharray="3 3"/>' });
          return;
        }
        if (a[0] === "N") {
          var ends = [0.23, 0.79].map(function (d) { return S.place(p.map(function (x) { return d * x; }), o); });
          out.push({ z: q.z / 2, svg: S.line([ends[0].x, ends[0].y], [ends[1].x, ends[1].y], "stick", t.f2) });
        }
        ball(p, 0.42, S.COLOURS[a[0]], a[0]);
      });
      ball([0, 0, 0], 0.45, CO, "Co");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<circle cx="' + CX + '" cy="' + CY + '" r="' + t.f2(v.reach / 100 * SCALE) + '" fill="#EAA915" fill-opacity="0.13" stroke="#B45309" stroke-width="1.4"/>' +
        S.paint(out) +
        '<text class="lab" x="10" y="20">' + (vi ? "quả cầu: " : "sphere: ") + v.reach + " pm</text>";
    },
  };
})());
