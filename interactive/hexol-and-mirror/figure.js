/* I2, chapter 3: the hexol ion [Co4(OH)6(NH3)12]6+, record 1525674, and on the right the same ion or its mirror image. The reader turns
   the right one and sees which parts lie on the left one. See figure.yaml. */
chbFigure("hexol-and-mirror", (function () {
  var S = chbSpace, W = 440, H = 300, SCALE = 20, NEAR = 0.6;                  // pixels for one angstrom; NEAR: this close counts as on top
  var CO = ["#CBD2DA", "#1F2328"], HUE = { "Λ": "#1D4ED8", "Δ": "#B45309" };
  // places in angstroms with cobalt at the origin, and the axis of the three blades toward the reader
  var ATOMS = [["Co", 0.0, 0.0, 0.0], ["Co", -1.336, 2.553, 0.004], ["Co", 2.87, -0.169, -0.039],
    ["Co", -1.551, -2.419, 0.008], ["N", 0.147, 3.279, -1.067], ["N", -3.034, -3.15, 1.079],
    ["N", -1.547, -4.031, -1.085], ["N", -0.177, -3.214, 1.189], ["N", -1.281, 4.119, 1.214],
    ["N", -2.65, 3.386, -1.2], ["N", -2.788, 1.746, 1.045], ["N", 2.721, -1.822, -1.078],
    ["N", 4.16, -1.073, 1.096], ["N", 4.268, 0.53, -1.201], ["N", 2.939, 1.54, 0.968],
    ["N", -2.869, -1.518, -1.156], ["O", 0.0, 1.593, 1.025], ["O", -1.292, 0.97, -1.036],
    ["O", 1.438, 0.675, -1.075], ["O", 1.392, -0.796, 1.025], ["O", -1.392, -0.797, 1.009],
    ["O", -0.118, -1.635, -0.975]];
  var BONDS = [[0, 16], [0, 17], [0, 18], [0, 19], [0, 20], [0, 21], [1, 4], [1, 8], [1, 9], [1, 10], [1, 16], [1, 17], [2, 11], [2, 12], [2, 13], [2, 14], [2, 18], [2, 19], [3, 5], [3, 6], [3, 7], [3, 15], [3, 20], [3, 21]];
  var BLADES = [[16, 17], [18, 19], [20, 21]];                                                        // the two atoms at the metal of each blade
  var SIZE = { Co: 0.5, N: 0.34, O: 0.4 };

  function image(v) { return ATOMS.map(function (a) { return [a[0], v.image === 2 ? -a[1] : a[1], a[2], a[3]]; }); }
  function moved(v) { return image(v).map(function (a) { return [a[0]].concat(S.view(a.slice(1), v.turn, v.tilt)); }); }
  function apart(p, q) { return Math.hypot(p[1] - q[1], p[2] - q[2], p[3] - q[3]); }
  // for each atom on the right that counts: the atom of the left ion under it, or -1
  function under(v) {
    return moved(v).map(function (a) {
      var hit = -1;
      ATOMS.forEach(function (b, i) { if (b[0] === a[0] && apart(a, b) < NEAR) { hit = i; } });
      return hit;
    });
  }
  function fits(v) {
    var u = under(v), n = { atoms: 0, blades: 0, metal: 0 }, ends = [].concat.apply([], BLADES);
    ends.forEach(function (i) { if (u[i] >= 0) { n.atoms += 1; } });
    ATOMS.forEach(function (a, i) { if (a[0] === "Co" && u[i] >= 0) { n.metal += 1; } });
    BLADES.forEach(function (b) {
      if (BLADES.some(function (d) { return (u[b[0]] === d[0] && u[b[1]] === d[1]) || (u[b[0]] === d[1] && u[b[1]] === d[0]); })) { n.blades += 1; }
    });
    return n;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = fits(v);
      return { cobalt: n.metal, atoms: n.atoms, blades: n.blades, say: n.blades === 3 ? "all" : n.metal === 4 ? "metal" : n.blades ? "one" : n.atoms === 6 ? "wrong" : "none" };
    },
    draw: function (v, m, t) {
      var u = under(v), left = {};
      u.forEach(function (i) { if (i >= 0) { left[i] = true; } });
      function one(list, cx, hand, hit) {
        var o = { turn: 0, tilt: 0, cx: cx, cy: 150, scale: SCALE }, out = [];
        BONDS.forEach(function (b) {
          var p = list[b[0]], q = list[b[1]], d = apart(p, q), e = [SIZE[p[0]] / d, 1 - SIZE[q[0]] / d].map(function (s) {
            return S.place([1, 2, 3].map(function (k) { return p[k] + s * (q[k] - p[k]); }), o);
          });
          out.push({ z: (p[3] + q[3]) / 2, svg: '<line x1="' + t.f2(e[0].x) + '" y1="' + t.f2(e[0].y) + '" x2="' + t.f2(e[1].x) + '" y2="' + t.f2(e[1].y) +
            '" stroke="' + (p[0] === "N" || q[0] === "N" ? "#8A94A3" : HUE[hand]) + '" stroke-width="' + (p[3] + q[3] > -0.6 ? 4 : 2.4) + '" stroke-linecap="round"/>' });
        });
        list.forEach(function (a, i) {
          var q = S.place(a.slice(1), o), r = SIZE[a[0]] * SCALE * q.f, c = a[0] === "Co" ? CO : S.COLOURS[a[0]], f = Math.max(9, 1.05 * r);
          var svg = '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r) + '" fill="' + c[0] + '"/>';
          if (hit(i)) { svg += '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r + 2.5) + '" fill="none" stroke="#16A34A" stroke-width="2.5"/>'; }
          svg += '<text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.36 * f) + '" font-size="' + t.f2(f) + '" fill="' + c[1] + '" text-anchor="middle">' + a[0] + "</text>";
          out.push({ z: a[3], svg: svg });
        });
        return S.paint(out) + '<text class="lab" x="' + cx + '" y="288" text-anchor="middle">' + hand + "</text>";
      }
      var other = v.image === 2 ? "Δ" : "Λ";
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        one(ATOMS, 110, "Λ", function (i) { return left[i]; }) + one(moved(v), 330, other, function (i) { return u[i] >= 0; }) +
        '<line x1="220" y1="12" x2="220" y2="288" stroke="#8A94A3" stroke-width="1" stroke-dasharray="4 4"/>';
    },
  };
})());
