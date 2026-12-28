/* M2, Chapter 4: the holes of the cubic stack fill one after the other; see figure.yaml. */
chbFigure("fill-the-cube", (function () {
  var S = chbSpace, W = 440, H = 320, s6 = Math.sqrt(6) / 2 - 1, s2 = Math.sqrt(2) - 1;
  var LARGE = [[0.5, 0.5, 0.5], [0.5, 0, 0], [0, 0.5, 0], [0, 0, 0.5]];
  var SMALL = [[0.25, 0.25, 0.25], [0.75, 0.75, 0.25], [0.75, 0.25, 0.75], [0.25, 0.75, 0.75], [0.75, 0.75, 0.75], [0.25, 0.25, 0.75], [0.25, 0.75, 0.25], [0.75, 0.25, 0.25]];
  function at(p) { return [2.6 * (p[0] - 0.5), 2.6 * (p[2] - 0.5), -2.6 * (p[1] - 0.5)]; }
  function copies(p) {                                          // the place p and all places on the walls that are the same place
    var out = [[]];
    p.forEach(function (x) { var next = []; out.forEach(function (q) { next.push(q.concat(x)); if (x === 0) next.push(q.concat(1)); }); out = next; });
    return out;
  }
  function count(v) { return Math.min(v.fill, v.kind === 1 ? 4 : 8); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = count(v), big = v.kind === 1, r = big ? s2 : s6, say = "part";
      if (n === 0) say = "empty";
      else if (big && v.fill > 4) say = "nomore";
      else if (n === 4) say = big ? "salt" : "zinc";
      else if (n === 8) say = "lithia";
      return { guests: n, share: n / 4, space: 100 * Math.PI / Math.sqrt(18) * (1 + n / 4 * r * r * r), say: say };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 160, scale: 58 }, out = [], places = v.kind === 1 ? LARGE : SMALL, n = count(v), c = v.kind === 1 ? "#0F6868" : "#B45309";
      function dot(p, r, look) { var q = S.place(at(p), o); out.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r * q.f) + '" ' + look + "/>" }); }
      [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]].forEach(function (p) { copies(p).forEach(function (q) { dot(q, 11, 'fill="#CBD5E1" stroke="#475569"'); }); });
      places.forEach(function (p, i) { copies(p).forEach(function (q) { dot(q, 8, i < n ? 'fill="' + c + '" stroke="#111827"' : 'fill="none" stroke="' + c + '" stroke-width="1.5" stroke-dasharray="3 3"'); }); });
      [0, 1, 2].forEach(function (i) { [0, 1].forEach(function (a) { [0, 1].forEach(function (b) {
        var k, p = [0, 0, 0], q = [0, 0, 0], u, w;
        p[(i + 1) % 3] = q[(i + 1) % 3] = a; p[(i + 2) % 3] = q[(i + 2) % 3] = b;
        for (k = 0; k < 8; k++) {
          p[i] = k / 8; q[i] = (k + 1) / 8;
          u = S.place(at(p), o); w = S.place(at(q), o);
          out.push({ z: (u.z + w.z) / 2, svg: '<line x1="' + t.f2(u.x) + '" y1="' + t.f2(u.y) + '" x2="' + t.f2(w.x) + '" y2="' + t.f2(w.y) + '" stroke="#64748B" stroke-width="1.5"/>' });
        }
      }); }); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
