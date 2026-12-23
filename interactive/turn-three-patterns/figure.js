/* I1, chapter 2: rock salt, caesium chloride and fluorite, to turn. Places in units of the edge of the cell. See figure.yaml. */
chbFigure("turn-three-patterns", (function () {
  var S = chbSpace, W = 440, H = 270, METAL = "#B190FE", OTHER = "#5DB77D";
  var FACES = [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]], T = [];
  [0.25, 0.75].forEach(function (x) { [0.25, 0.75].forEach(function (y) { [0.25, 0.75].forEach(function (z) { T.push([x, y, z]); }); }); });
  // names, places of the metal ion, places of the other ion, shortest distance, neighbours, constant, ions in the formula
  var KINDS = [
    { say: "salt", names: ["Na⁺", "Cl⁻"], sites: [[[0.5, 0, 0], [0, 0.5, 0], [0, 0, 0.5], [0.5, 0.5, 0.5]], FACES], d: 0.5, near: [6, 6], m: 1.747565, ions: 2 },
    { say: "caesium", names: ["Cs⁺", "Cl⁻"], sites: [[[0.5, 0.5, 0.5]], [[0, 0, 0]]], d: Math.sqrt(3) / 2, near: [8, 8], m: 1.762675, ions: 2 },
    { say: "fluorite", names: ["Ca²⁺", "F⁻"], sites: [FACES, T], d: Math.sqrt(3) / 4, near: [8, 4], m: 2.519392, ions: 3 }];

  function far(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  function places(k, show) {
    var all = [], out = [], mid, x, y, z;
    KINDS[k].sites.forEach(function (list, kind) { list.forEach(function (p) {
      for (x = -1; x <= 2; x++) for (y = -1; y <= 2; y++) for (z = -1; z <= 2; z++) all.push([p[0] + x, p[1] + y, p[2] + z, kind]);
    }); });
    if (!show) {
      out = all.filter(function (p) { return Math.min(p[0], p[1], p[2]) >= 0 && Math.max(p[0], p[1], p[2]) <= 1; });
      return out.map(function (p) { return [p[0] - 0.5, p[1] - 0.5, p[2] - 0.5, p[3]]; });
    }
    mid = KINDS[k].sites[show - 1][0];
    out = all.filter(function (p) { return far(p, mid) < KINDS[k].d + 0.01 && (p[3] !== show - 1 || far(p, mid) < 0.01); });
    return out.map(function (p) { return [p[0] - mid[0], p[1] - mid[1], p[2] - mid[2], p[3]]; });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = KINDS[v.pattern];
      return { near: k.near[v.show === 2 ? 1 : 0], m: k.m, per: k.m / k.ions, say: k.say };
    },
    draw: function (v, m, t) {
      var k = KINDS[v.pattern], ions = places(v.pattern, v.show), scale = v.show ? 78 / k.d : 138, parts = [];
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: scale }, unit = Math.min(scale * k.d, 78);
      ions.forEach(function (p, i) {
        ions.forEach(function (q, j) {
          if (j <= i || Math.abs(far(p, q) - k.d) > 0.01) return;
          var u = unit * (p[3] ? 0.29 : 0.23) / scale / k.d, w = 1 - unit * (q[3] ? 0.29 : 0.23) / scale / k.d;
          function on(f) { return S.place([p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]), p[2] + f * (q[2] - p[2])], o); }
          var a = on(u), b = on(w);
          parts.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" style="stroke-width:2.2;stroke:var(--ink, #1a1a1a);stroke-opacity:0.45"/>' });
        });
      });
      ions.forEach(function (p) {
        var a = S.place(p, o), r = unit * (p[3] ? 0.29 : 0.23) * a.f, mid = v.show && far(p, [0, 0, 0]) < 0.01;
        parts.push({ z: a.z + 0.001, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + (p[3] ? OTHER : METAL) + '" stroke="#1a1a1a" stroke-width="' + (mid ? 2.4 : 0.8) + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<circle cx="18" cy="20" r="7" fill="' + METAL + '" stroke="#1a1a1a" stroke-width="0.8"/>' + '<text class="lab" x="30" y="24">' + k.names[0] + "</text>" +
        '<circle cx="18" cy="42" r="8.5" fill="' + OTHER + '" stroke="#1a1a1a" stroke-width="0.8"/>' + '<text class="lab" x="30" y="46">' + k.names[1] + "</text>";
    }
  };
})());
