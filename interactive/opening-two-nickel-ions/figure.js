/* I2, chapter 11: a nickel ion with six ammonia or with three en, turned by the reader. The en ion has the measured places of entry 2300357 of the
   Crystallography Open Database, in angstroms from nickel. The ammonia ion is an ideal octahedron with the distance of entry 2010746. The hydrogens
   are left out. The still picture is in figs/I2/i2-11-opening.py. */
chbFigure("opening-two-nickel-ions", (function () {
  var S = chbSpace, W = 420, H = 300, SCALE = 40, NICKEL = "#8FBCA3";
  var EN = [
    ["N", 1.003, 1.482, -1.159], ["C", 2.407, 1.515, -0.730], ["C", 2.517, 1.326, 0.730], ["N", 1.786, 0.127, 1.159],
    ["N", -1.002, 1.482, 1.159], ["C", -2.406, 1.515, 0.730], ["C", -2.516, 1.326, -0.730], ["N", -1.785, 0.127, -1.159],
    ["N", -0.782, -1.610, 1.159], ["C", -0.109, -2.843, 0.730], ["C", 0.110, -2.843, -0.730], ["N", 0.783, -1.610, -1.159]];
  var SIX = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]].map(function (u) { return ["N", 2.126 * u[0], 2.126 * u[1], 2.126 * u[2]]; });
  var CHAINS = [];
  [0, 4, 8].forEach(function (k) { CHAINS.push([k, k + 1, 1], [k + 1, k + 2, 1], [k + 2, k + 3, 1]); });

  function long(a) { return Math.hypot(a[1], a[2], a[3]); }
  function far(a, b) { return Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]); }
  function hands(list) { return list.filter(function (a) { return a[0] === "N"; }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var list = hands(v.ion === 1 ? SIX : EN), p = list[0], q = v.ion === 1 ? list[2] : list[1], a = long(p), b = long(q), c = far(p, q);
      return { much: v.ion === 1 ? 6 : 3, hands: list.length, away: 100 * list.reduce(function (s, n) { return s + long(n); }, 0) / list.length,
        angle: Math.acos((a * a + b * b - c * c) / (2 * a * b)) * 180 / Math.PI, say: v.ion === 1 ? "single" : "pairs" };
    },
    draw: function (v, m, t) {
      function f(x) { return x.toFixed(2); }
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, list = v.ion === 1 ? SIX : EN, hub = S.place([0, 0, 0], o), r = SCALE * hub.f * 0.55;
      var parts = S.molecule({ atoms: list, bonds: v.ion === 1 ? [] : CHAINS }, o, f);
      list.forEach(function (a) {
        if (a[0] !== "N") return;
        var d = long(a), at = S.place([a[1], a[2], a[3]], o);
        var ends = [0.5 / d, 1 - 0.36 / d].map(function (g) { return S.place([g * a[1], g * a[2], g * a[3]], o); });
        parts.push({ z: (hub.z + at.z) / 2, svg: '<line x1="' + f(ends[0].x) + '" y1="' + f(ends[0].y) + '" x2="' + f(ends[1].x) + '" y2="' + f(ends[1].y) +
          '" stroke="#8A94A3" stroke-width="5"/>' });
      });
      parts.push({ z: hub.z, svg: '<circle class="atom" cx="' + f(hub.x) + '" cy="' + f(hub.y) + '" r="' + f(r) + '" fill="' + NICKEL + '"/><text class="symbol" x="' +
        f(hub.x) + '" y="' + f(hub.y + 0.32 * r) + '" font-size="' + f(0.9 * r) + '" fill="#1F2328" text-anchor="middle">Ni</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
