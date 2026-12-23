/* E1, chapter 3: one cell of hydroxyapatite to turn, with the pipes at its corners. The places come from the measured crystals (cod9001233, and cod9001232
   for the height of fluoride), and the symmetry P 63/m makes all of them from one each. In angstroms; the pipes stand upright. See figure.yaml. */
chbFigure("apatite-turn", (function () {
  var S = chbSpace, W = 440, H = 280, A = 9.4166, C = 6.8745;
  var CA = "#C084CF", P = "#B45309", O = "#F3E3CF", OH = "#8FA8EE", HYD = "#FFFFFF", F = "#5CB377", LINE = "#1a1a1a";
  var CALCIUM = [], GROUPS = [], CORNERS = [[0, 0], [1, 0], [1, 1], [0, 1]];

  function orbit(p) {
    var x = p[0], y = p[1], z = p[2], out = [];
    var all = [[x, y, z], [-y, x - y, z], [-x + y, -x, z], [-x, -y, z + 0.5], [y, -x + y, z + 0.5], [x - y, x, z + 0.5]];
    all = all.concat(all.map(function (q) { return [-q[0], -q[1], -q[2]]; }));
    all.forEach(function (q) {
      q = q.map(function (u) { u = u - Math.floor(u); return u > 0.9995 ? 0 : u; });
      var seen = out.some(function (o) {
        return o.every(function (u, i) { var d = Math.abs(u - q[i]); return Math.min(d, 1 - d) < 0.002; });
      });
      if (!seen) out.push(q);
    });
    return out;
  }
  function place(q) { return [A * (q[0] - q[1] / 2), C * q[2], -A * q[1] * Math.sqrt(3) / 2]; }
  function far(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  function around(list, use) {
    list.forEach(function (q) {
      for (var i = -2; i <= 2; i++) for (var j = -2; j <= 2; j++) for (var k = -1; k <= 1; k++) use([q[0] + i, q[1] + j, q[2] + k]);
    });
  }
  function inside(q) { return q.every(function (u) { return u >= -0.02 && u <= 1.02; }); }

  around(orbit([0.66667, 0.33333, 0.00144]), function (q) { if (inside(q)) CALCIUM.push(place(q)); });
  around(orbit([-0.00657, 0.24706, 0.25]), function (q) {
    var p = place(q);
    if (q[2] < 0 || q[2] > 1) return;
    if (CORNERS.some(function (c) { var a = place([c[0], c[1], q[2]]); return far(a, p) < 2.6; })) CALCIUM.push(p);
  });
  var oxygen = [];
  [[0.485, 0.3289, 0.25], [0.4649, 0.5871, 0.25], [0.258, 0.3435, 0.0703]].forEach(function (o) { around(orbit(o), function (q) { oxygen.push(place(q)); }); });
  around(orbit([0.3686, 0.39866, 0.25]), function (q) {
    if (inside(q)) GROUPS.push({ p: place(q), o: oxygen.filter(function (r) { return far(r, place(q)) < 1.7; }) });
  });
  var MID = place([0.5, 0.5, 0.5]);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { oh: 2 - v.n, f: v.n, heavier: 100 * v.n * (18.998 - 15.999 - 1.008) / (2 * 502.307),
        say: v.tilt >= 60 ? "above" : v.n === 2 ? "full" : v.n === 1 ? "half" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 165, cy: H / 2, scale: 14.5 }, all = [], vi = t.lang === "vi";
      function at(p) { return S.place([p[0] - MID[0], p[1] - MID[1], p[2] - MID[2]], o, true); }
      function ball(p, r, fill) {
        var q = at(p);
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(o.scale * q.f * r) + '" fill="' + fill + '" stroke="' + LINE + '" stroke-width="0.8"/>' });
        return q;
      }
      function stick(a, b, colour, wide) {
        all.push({ z: (a.z + b.z) / 2 - 0.01, svg: '<line style="stroke:' + colour + '" stroke-width="' + wide + '" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"/>' });
      }
      CORNERS.forEach(function (c, i) {
        var d = CORNERS[(i + 1) % 4], low = at(place([c[0], c[1], 0])), high = at(place([c[0], c[1], 1]));
        stick(low, high, "var(--ink, #1a1a1a)", 1);
        stick(low, at(place([d[0], d[1], 0])), "var(--ink, #1a1a1a)", 1);
        stick(high, at(place([d[0], d[1], 1])), "var(--ink, #1a1a1a)", 1);
        [0.25, 0.75].forEach(function (z, k) {
          if (k < v.n) { ball(place([c[0], c[1], z]), 0.62, F); return; }
          ball(place([c[0], c[1], z - 0.0521]), 0.62, OH);
          ball(place([c[0], c[1], z - 0.21]), 0.3, HYD);
        });
      });
      CALCIUM.forEach(function (p) { ball(p, 0.48, CA); });
      GROUPS.forEach(function (g) {
        var a = ball(g.p, 0.36, P);
        g.o.forEach(function (r) { stick(a, ball(r, 0.36, O), P, 2.4); });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[CA, "calcium"], [P, "phosphate"], [OH, "hydroxide"], [F, "fluoride"]].forEach(function (r, i) {
        out += '<circle cx="342" cy="' + (26 + 24 * i) + '" r="7" fill="' + r[0] + '" stroke="' + LINE + '" stroke-width="0.8"/><text class="lab" x="356" y="' + (30 + 24 * i) + '">' + r[1] + "</text>";
      });
      return out + '<text class="num" x="330" y="' + (H - 12) + '">' + (vi ? "cạnh đáy 0,94 nm" : "side 0.94 nm") + "</text>";
    },
  };
})());
