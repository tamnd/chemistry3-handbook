/* M3, chapter 3: the cell of alumina to turn. The places come from a measured crystal, and the symmetry R -3 c makes all of them from one each.
   In angstroms; the long edge stands upright. With show = 3 one layer of oxygen in four cells and the aluminium above it. See figure.yaml. */
chbFigure("cell-of-alumina", (function () {
  var S = chbSpace, W = 440, H = 300, A = 4.7606, C = 12.994, LINE = "#1a1a1a", OX = "#E0A67E", AL = "#94A3B8";
  var O = 3 * 15.999, M = 2 * 26.982, SAY = ["all", "oxygen", "aluminium", "layer"], CORNERS = [[0, 0], [1, 0], [1, 1], [0, 1]];

  function orbit(p) {
    var x = p[0], y = p[1], z = p[2], out = [];
    var all = [[x, y, z], [-y, x - y, z], [y - x, -x, z], [y, x, 0.5 - z], [x - y, -y, 0.5 - z], [-x, y - x, 0.5 - z]];
    all = all.concat(all.map(function (q) { return [-q[0], -q[1], -q[2]]; }));
    all.forEach(function (q) {
      [[0, 0, 0], [2 / 3, 1 / 3, 1 / 3], [1 / 3, 2 / 3, 2 / 3]].forEach(function (s) {
        var r = q.map(function (u, i) { u += s[i]; u -= Math.floor(u); return u > 0.9995 ? 0 : u; });
        var seen = out.some(function (o) {
          return o.every(function (u, i) { var d = Math.abs(u - r[i]); return Math.min(d, 1 - d) < 0.002; });
        });
        if (!seen) out.push(r);
      });
    });
    return out;
  }
  function place(q) { return [A * (q[0] - q[1] / 2), C * q[2], -A * q[1] * Math.sqrt(3) / 2]; }
  function fill(list, wide, high) {
    var out = [], e = 0.004;
    list.forEach(function (q) {
      for (var i = -1; i <= wide; i++) for (var j = -1; j <= wide; j++) for (var k = -1; k <= 1; k++) {
        var r = [q[0] + i, q[1] + j, q[2] + k];
        if (r[0] > -e && r[1] > -e && r[0] < wide + e && r[1] < wide + e && r[2] > high[0] - e && r[2] < high[1] + e) out.push(r);
      }
    });
    return out;
  }
  var al = orbit([0, 0, 0.35217]), ox = orbit([0.69365, 0, 0.25]);
  var ALL = [fill(al, 1, [0, 1]), fill(ox, 1, [0, 1])], FLOOR = [fill(al, 2, [0.27, 0.4]), fill(ox, 2, [0.25, 0.25])], EMPTY = fill([[2 / 3, 1 / 3, 1 / 3]], 2, [0.3, 0.4]);

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { ions: [30, 18, 12, 5][v.show], share: 100 * [1, O / (O + M), M / (O + M), 1 / 6][v.show], say: SAY[v.show] };
    },
    draw: function (v, m, t) {
      var one = v.show === 3, o = { turn: v.turn, tilt: v.tilt, cx: 150, cy: H / 2, scale: one ? 14.5 : 17.5 }, all = [], vi = t.lang === "vi", out;
      var wide = one ? 2 : 1, mid = place([wide / 2, wide / 2, one ? 0.3 : 0.5]);
      function at(p) { return S.place([p[0] - mid[0], p[1] - mid[1], p[2] - mid[2]], o, true); }
      function ball(p, r, colour, dash) {
        var q = at(place(p));
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(o.scale * q.f * r) + '" fill="' + colour + '" stroke="' + (dash ? "var(--ink, #1a1a1a)" : LINE) + '" stroke-width="' + (dash ? 1.4 : 0.8) + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + "/>" });
      }
      function stick(a, b) {
        all.push({ z: (a.z + b.z) / 2 - 0.01, svg: '<line style="stroke:var(--ink, #1a1a1a)" stroke-width="1" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"/>' });
      }
      if (!one) CORNERS.forEach(function (c, i) {
        var d = CORNERS[(i + 1) % 4], low = at(place([c[0], c[1], 0])), high = at(place([c[0], c[1], 1]));
        stick(low, high); stick(low, at(place([d[0], d[1], 0]))); stick(high, at(place([d[0], d[1], 1])));
      });
      if (v.show !== 2) (one ? FLOOR : ALL)[1].forEach(function (p) { ball(p, one ? 1.05 : 0.62, OX); });
      if (v.show !== 1) (one ? FLOOR : ALL)[0].forEach(function (p) { ball(p, one ? 0.5 : 0.42, AL); });
      if (one) EMPTY.forEach(function (p) { ball(p, 0.45, "none", true); });
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[OX, "oxygen", 1], [AL, vi ? "aluminium" : "aluminium", 2]].forEach(function (k, i) {
        var y = 60 + 30 * i, on = !v.show || one || v.show === k[2] ? 1 : 0.25;
        out += '<g opacity="' + on + '"><circle cx="305" cy="' + (y - 4) + '" r="8" fill="' + k[0] + '" stroke="' + LINE + '" stroke-width="0.8"/><text class="lab" x="320" y="' + y + '">' + k[1] + "</text></g>";
      });
      if (one) out += '<circle cx="305" cy="116" r="8" fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="1.4" stroke-dasharray="4 3"/><text class="lab" x="320" y="120">' + (vi ? "hốc trống" : "empty hole") + "</text>";
      return out + '<text class="num" x="296" y="' + (H - 44) + '">' + (vi ? "cạnh đáy 476 pm" : "edge below 476 pm") + '</text><text class="num" x="296" y="' + (H - 26) + '">' + (vi ? "cao 1299 pm" : "height 1299 pm") + "</text>";
    },
  };
})());
