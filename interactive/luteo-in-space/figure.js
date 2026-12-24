/* I2, chapter 1: one cobalt atom in the crystal of [Co(NH3)6]Cl3 and what stands round it, from the record 2106540. The reader turns
   the crystal and lets a sphere grow round the cobalt. See figure.yaml. */
chbFigure("luteo-in-space", (function () {
  var S = chbSpace, W = 440, H = 330, CX = 220, CY = 165, SCALE = 25;      // pixels for one angstrom
  var CO = ["#CBD2DA", "#1F2328"];
  // places round the cobalt atom Co4 in angstroms; for each one the opposite place is an atom too
  var HALF = [["N", 0, 1.955, 0], ["N", 1.139, 0, 1.594], ["N", 1.599, 0, -1.172],
    ["Cl", 4.254, 0, 0.718], ["Cl", 0.686, 0, -4.381], ["Cl", 1.993, -2.916, 2.960], ["Cl", 1.993, 2.916, 2.960],
    ["Cl", 2.309, -3.666, -1.585], ["Cl", 2.309, 3.666, -1.585]];
  var ATOMS = [];
  HALF.forEach(function (a) { ATOMS.push(a, [a[0], -a[1], -a[2], -a[3]]); });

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
