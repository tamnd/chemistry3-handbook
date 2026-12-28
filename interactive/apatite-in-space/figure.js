/* T4, chapter 8: one box of fluorapatite to turn, one kind of ion at a time. The places come from a measured crystal, and the symmetry P 63/m makes all of
   them from one each. In angstroms; the edges with fluoride stand upright. See figure.yaml. */
chbFigure("apatite-in-space", (function () {
  var S = chbSpace, W = 440, H = 290, A = 9.3874, C = 6.8920, LINE = "#1a1a1a", O = "#F3E3CF";
  var KINDS = [["#C084CF", "calcium", 10, 40.078], ["#B45309", "phosphate", 6, 30.974 + 4 * 15.999], ["#5CB377", "fluoride", 2, 18.998]];
  var MASS = KINDS.reduce(function (sum, k) { return sum + k[2] * k[3]; }, 0), SAY = ["all", "calcium", "phosphate", "fluoride"];
  var CALCIUM = [], GROUPS = [], CORNERS = [[0, 0], [1, 0], [1, 1], [0, 1]], oxygen = [];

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

  [[0.66667, 0.33333, 0], [0.99103, 0.24124, 0.25]].forEach(function (p) { around(orbit(p), function (q) { if (inside(q)) CALCIUM.push(place(q)); }); });
  [[0.4845, 0.3257, 0.25], [0.4665, 0.5865, 0.25], [0.2563, 0.3408, 0.0713]].forEach(function (o) { around(orbit(o), function (q) { oxygen.push(place(q)); }); });
  around(orbit([0.36863, 0.39783, 0.25]), function (q) {
    if (inside(q)) GROUPS.push({ p: place(q), o: oxygen.filter(function (r) { return far(r, place(q)) < 1.7; }) });
  });
  var MID = place([0.5, 0.5, 0.5]);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = v.show ? KINDS[v.show - 1] : null;
      return { ions: k ? k[2] : 18, share: k ? 100 * k[2] * k[3] / MASS : 100, say: SAY[v.show] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 145, cy: H / 2, scale: 13.5 }, all = [], vi = t.lang === "vi", out;
      function at(p) { return S.place([p[0] - MID[0], p[1] - MID[1], p[2] - MID[2]], o, true); }
      function seen(k) { return !v.show || v.show === k; }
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
        if (seen(3)) [0.25, 0.75].forEach(function (z) { ball(place([c[0], c[1], z]), 0.6, KINDS[2][0]); });
      });
      if (seen(1)) CALCIUM.forEach(function (p) { ball(p, 0.5, KINDS[0][0]); });
      if (seen(2)) GROUPS.forEach(function (g) {
        var a = ball(g.p, 0.4, KINDS[1][0]);
        g.o.forEach(function (r) { stick(a, ball(r, 0.36, O), KINDS[1][0], 2.4); });
      });
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      KINDS.forEach(function (k, i) {
        var y = 70 + 58 * i, part = k[2] * k[3] / MASS, on = seen(i + 1) ? 1 : 0.25;
        out += '<g opacity="' + on + '"><circle cx="302" cy="' + (y - 4) + '" r="7" fill="' + k[0] + '" stroke="' + LINE + '" stroke-width="0.8"/>';
        out += '<text class="lab" x="315" y="' + y + '">' + k[1] + ": " + k[2] + "</text>";
        out += '<rect x="296" y="' + (y + 10) + '" width="' + t.f2(130 * part) + '" height="10" fill="' + k[0] + '"/>';
        out += '<rect x="296" y="' + (y + 10) + '" width="130" height="10" fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="0.8"/></g>';
      });
      out += '<text class="num" x="361" y="36" text-anchor="middle">' + (vi ? "phần khối lượng" : "share of the mass") + "</text>";
      return out + '<text class="num" x="361" y="' + (H - 40) + '" text-anchor="middle">' + (vi ? "cạnh 0,94 nm" : "side 0.94 nm") + '</text><text class="num" x="361" y="' + (H - 24) + '" text-anchor="middle">' + (vi ? "cao 0,69 nm" : "height 0.69 nm") + "</text>";
    },
  };
})());
