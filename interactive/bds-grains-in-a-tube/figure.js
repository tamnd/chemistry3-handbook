/* T6, chapter 11: the 47 grains of the still picture in a tube four grains wide, to turn and to cut at a height. Places in thousandths of a grain.
   The empty share of a cut is what the discs leave free of the inner half of the tube and of the ring of half a grain at the wall. See figure.yaml. */
chbFigure("bds-grains-in-a-tube", (function () {
  var S = chbSpace, W = 440, H = 290, GRAINS = [
    [-16, -11, 500], [1401, 495, 500], [-984, -546, 500], [160, -1358, 500], [193, 1116, 500], [966, -414, 500], [-1190, 696, 500],
    [-684, -1335, 1036], [-636, 1359, 1004], [617, 455, 1119], [916, -1188, 1132], [-1500, 7, 1155], [53, -687, 1234], [-577, 385, 1227],
    [1496, -109, 1291], [515, 1409, 1400], [-847, -565, 1652], [1306, 739, 1787], [-1120, 997, 1801], [241, -1480, 1812], [803, -529, 1876],
    [73, 683, 1927], [-1494, 136, 2147], [-92, -256, 2231], [-653, -1350, 2240], [-417, 1441, 2357], [1500, -32, 2393], [730, 1310, 2372],
    [840, -1242, 2577], [-665, 496, 2576], [603, 302, 2684], [-1317, -717, 2637], [-50, -963, 2937], [23, 984, 3130], [-1471, 296, 3134],
    [1034, -460, 3168], [1159, 952, 3202], [-149, -21, 3258], [-952, 1159, 3267], [-900, -1200, 3407], [635, -1359, 3548], [672, 270, 3748],
    [-964, -275, 3780], [-107, -773, 3917], [558, 1392, 3869], [-436, 642, 3950], [1271, -797, 4079]
  ];
  GRAINS = GRAINS.map(function (b) { return [b[0] / 1000, b[1] / 1000, b[2] / 1000]; });

  function shared(r, R, d) {                                                  /* the area that two discs have in common */
    if (d <= Math.abs(R - r)) return Math.PI * Math.min(r, R) * Math.min(r, R);
    if (d >= R + r) return 0;
    var a = Math.acos((d * d + r * r - R * R) / (2 * d * r)), b = Math.acos((d * d + R * R - r * r) / (2 * d * R));
    return r * r * (a - Math.sin(2 * a) / 2) + R * R * (b - Math.sin(2 * b) / 2);
  }
  function discs(cut) {
    var out = [];
    GRAINS.forEach(function (b) {
      var q = 0.25 - (cut - b[2]) * (cut - b[2]);
      if (q > 0) out.push([b[0], b[1], Math.sqrt(q)]);
    });
    return out;
  }
  function hull(p) {                                                          /* the outline round a set of points on the page */
    p.sort(function (a, b) { return a.x - b.x || a.y - b.y; });
    function half(q) {
      var o = [];
      q.forEach(function (c) {
        var a, b;
        while (o.length > 1) {
          a = o[o.length - 2];
          b = o[o.length - 1];
          if ((b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x) > 0) break;
          o.pop();
        }
        o.push(c);
      });
      o.pop();
      return o;
    }
    return half(p.slice()).concat(half(p.slice().reverse()));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var inner = 0, outer = 0, all = discs(v.cut), i, w;
      all.forEach(function (d) {
        var far = Math.hypot(d[0], d[1]);
        inner += shared(d[2], 1, far);
        outer += Math.PI * d[2] * d[2] - shared(d[2], 1.5, far);
      });
      i = 100 * (1 - inner / Math.PI);
      w = 100 * (1 - outer / (1.75 * Math.PI));
      return { grains: all.length, inner: i, wall: w, say: w - i >= 20 ? "wide" : "less" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 138, cy: 150, scale: 46 }, vi = t.lang === "vi", all = [], out = "", b = v.tilt * Math.PI / 180, i, x = 350, y = 140, s = 36;
      function spot(p) { return S.place([p[0], p[2] - 1.9, p[1]], o, true); }
      function path(q) { return q.map(function (p, k) { return (k ? "L" : "M") + t.f2(p.x) + " " + t.f2(p.y); }).join("") + "Z"; }
      function circle(r, cx, cy, z) {
        var q = [], k;
        for (k = 0; k < 36; k++) q.push(spot([cx + r * Math.cos(k * Math.PI / 18), cy + r * Math.sin(k * Math.PI / 18), z]));
        return q;
      }
      function edge(z) { return '<path class="axis" fill="none" d="' + path(circle(2, 0, 0, z)) + '"/>'; }
      out += '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + edge(0);
      GRAINS.forEach(function (g) {
        var up = v.cut - g[2], c = spot(g), q, k, a, svg, z, shade = 0.5 + c.z / 6;
        if (up <= -0.5) return;
        svg = 'stroke="#8A6D52" stroke-width="1" fill="rgb(' + Math.round(170 + 50 * shade) + "," + Math.round(140 + 55 * shade) + "," + Math.round(112 + 62 * shade) + ')"';
        if (up >= 0.5) {
          all.push({ z: c.z, svg: '<circle cx="' + t.f2(c.x) + '" cy="' + t.f2(c.y) + '" r="' + t.f2(0.5 * o.scale) + '" ' + svg + "/>" });
          return;
        }
        a = Math.sqrt(0.25 - up * up);
        q = circle(a, g[0], g[1], v.cut);
        z = path(q.slice());
        for (k = 0; k < 72; k++) if (0.5 * Math.sin(k * Math.PI / 36) * Math.cos(b) <= up) q.push({ x: c.x + 0.5 * o.scale * Math.cos(k * Math.PI / 36), y: c.y - 0.5 * o.scale * Math.sin(k * Math.PI / 36) });
        svg = '<path d="' + path(hull(q)) + '" ' + svg + "/>";
        if (v.tilt > 0) svg += '<path d="' + z + '" fill="#C2570C" stroke="#7C2D12" stroke-width="0.8"/>';
        all.push({ z: c.z, svg: svg });
      });
      out += S.paint(all) + edge(v.cut);
      for (i = -1; i < 2; i += 2) out += '<line class="axis" x1="' + (o.cx + 92 * i) + '" y1="' + t.f2(o.cy + 1.9 * 46 * Math.cos(b)) + '" x2="' + (o.cx + 92 * i) + '" y2="' + t.f2(o.cy - (v.cut - 1.9) * 46 * Math.cos(b)) + '"/>';
      out += '<circle cx="' + x + '" cy="' + y + '" r="' + 2 * s + '" fill="none" class="axis"/>';
      discs(v.cut).forEach(function (d) { out += '<circle cx="' + t.f2(x + s * d[0]) + '" cy="' + t.f2(y + s * d[1]) + '" r="' + t.f2(s * d[2]) + '" fill="#C2570C"/>'; });
      [1, 1.5].forEach(function (r) { out += '<circle cx="' + x + '" cy="' + y + '" r="' + s * r + '" fill="none" stroke="#1864AB" stroke-width="1.4" stroke-dasharray="4 3"/>'; });
      return out + '<text class="lab" x="' + x + '" y="' + (y + 2 * s + 20) + '" text-anchor="middle">' + (vi ? "mặt cắt, nhìn từ trên" : "the cut, from above") + "</text>";
    },
  };
})());
