/* I2, chapter 3: the ion [Co(en)3]3+, record 2200710, and on the right the same ion or its mirror image. The reader turns
   the right one and sees which parts lie on the left one. See figure.yaml. */
chbFigure("propeller-left-right", (function () {
  var S = chbSpace, W = 440, H = 300, SCALE = 32, NEAR = 0.6;                  // pixels for one angstrom; NEAR: this close counts as on top
  var CO = ["#CBD2DA", "#1F2328"], HUE = { "Λ": "#1D4ED8", "Δ": "#B45309" };
  // places in angstroms with cobalt at the origin, and the axis of the three blades toward the reader
  var ATOMS = [["C", -1.237, 2.401, 0.795], ["C", -1.382, 2.393, -0.692], ["C", -1.695, -2.185, 0.708],
    ["C", -1.538, -2.23, -0.793], ["C", 2.719, -0.76, 0.404], ["C", 2.762, 0.574, -0.316],
    ["Co", 0.0, 0.0, 0.0], ["N", 0.0, 1.614, 1.096], ["N", -1.29, 0.966, -1.141],
    ["N", -1.417, -0.774, 1.129], ["N", -0.226, -1.607, -1.113], ["N", 1.417, -0.84, 1.1],
    ["N", 1.491, 0.652, -1.098]];
  var BONDS = [[6, 7], [6, 8], [6, 9], [6, 10], [6, 11], [6, 12], [0, 1], [0, 7], [1, 8], [2, 3], [2, 9], [3, 10], [4, 5], [4, 11], [5, 12]];
  var BLADES = [[7, 8], [9, 10], [11, 12]];                                                        // the two atoms at the metal of each blade
  var SIZE = { Co: 0.42, N: 0.32, C: 0.26 };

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
      return { atoms: n.atoms, blades: n.blades, say: n.blades === 3 ? "all" : n.blades ? "one" : n.atoms === 6 ? "wrong" : "none" };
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
            '" stroke="' + (false ? "#8A94A3" : HUE[hand]) + '" stroke-width="' + (p[3] + q[3] > -0.6 ? 4 : 2.4) + '" stroke-linecap="round"/>' });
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
