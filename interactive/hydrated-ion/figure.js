/* P2, chapter 2: an ion with six water molecules, turned by the reader. Distances in angstroms from figure.yaml. The
   balls are drawn from back to front, and a ball farther back is paler. The radii are signs and not sizes. */
chbFigure("hydrated-ion", (function () {
  var W = 400, H = 260, CX = 200, CY = 128, S = 24, RAD = Math.PI / 180;
  var OH = 0.97, HALF = 52.25 * RAD, LONG = { 1: 2.34, 2: 3.16 }, TILT = 22 * RAD;
  var AXES = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
  var SIDES = [[0, 1, 0], [0, 0, 1], [0, 0, 1], [1, 0, 0], [1, 0, 0], [0, 1, 0]];
  var LOOK = { O: ["#C30503", 0.66], H: ["#FFFFFF", 0.42], 1: ["#B190FE", 0.95], 2: ["#5DB77D", 1.5] };

  function along(p, k, u, m, v) { return [0, 1, 2].map(function (i) { return p[i] + k * u[i] + m * v[i]; }); }
  function atoms(ion, far) {
    var out = [[String(ion), [0, 0, 0]]];
    AXES.forEach(function (u, k) {
      var v = SIDES[k], o = along([0, 0, 0], LONG[ion] + far, u, 0, v);
      out.push(["O", o]);
      if (ion === 1) {
        out.push(["H", along(o, OH * Math.cos(HALF), u, OH * Math.sin(HALF), v)]);
        out.push(["H", along(o, OH * Math.cos(HALF), u, -OH * Math.sin(HALF), v)]);
      } else {
        out.push(["H", along(o, -OH, u, 0, v)]);
        out.push(["H", along(o, -OH * Math.cos(2 * HALF), u, OH * Math.sin(2 * HALF), v)]);
      }
    });
    return out;
  }
  function size(p) { return Math.sqrt(p[0] * p[0] + p[1] * p[1] + p[2] * p[2]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = 1e9, o = 1e9;
      atoms(v.ion, v.far).forEach(function (a) {
        if (a[0] === "H") h = Math.min(h, size(a[1]));
        if (a[0] === "O") o = Math.min(o, size(a[1]));
      });
      return { o: o, h: h, say: v.far > 0.05 ? "apart" : v.ion === 1 ? "sodium" : "chloride" };
    },
    draw: function (v, m, t) {
      var a = v.turn * RAD, vi = t.lang === "vi", s = Math.min(S, 118 / (LONG[v.ion] + v.far + 1.2));
      var seen = atoms(v.ion, v.far).map(function (b) {
        var x = b[1][0] * Math.cos(a) - b[1][1] * Math.sin(a), y = b[1][0] * Math.sin(a) + b[1][1] * Math.cos(a), z = b[1][2];
        return { s: b[0], x: x, y: z * Math.cos(TILT) + y * Math.sin(TILT), d: -y * Math.cos(TILT) + z * Math.sin(TILT) };
      }).sort(function (p, q) { return p.d - q.d; });
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      seen.forEach(function (b) {
        var x = CX + s * b.x, y = CY - s * b.y, back = Math.max(0, Math.min(1, -b.d / 5));
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(s * LOOK[b.s][1]) + '" fill="' + LOOK[b.s][0] +
          '" stroke="#1a1a1a" stroke-width="0.8"/>');
        if (back > 0.05) out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(s * LOOK[b.s][1]) + '" fill="#ffffff" fill-opacity="' + t.f2(0.55 * back) + '"/>');
        if (b.s === "1" || b.s === "2") out.push('<text class="lab" style="fill:#1a1a1a" x="' + t.f2(x) + '" y="' + t.f2(y + 4) + '" text-anchor="middle">' + (b.s === "1" ? "Na⁺" : "Cl⁻") + "</text>");
      });
      out.push('<text class="lab" x="8" y="' + (H - 8) + '">' + (vi ? "đỏ: oxygen, trắng: hydrogen" : "red: oxygen, white: hydrogen") + "</text>");
      return out.join("");
    },
  };
})());
