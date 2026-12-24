/* F7, chapter 3: pieces of rock salt that go through a point in the middle to the other side; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("salt-with-a-centre", (function () {
  var S = chbSpace, W = 400, H = 290, SODIUM = "#AB5CF2", CHLORIDE = "#5DB77D", PURPLE = "#86198F";
  var SIZES = [[3, 3, 3], [4, 3, 3], [2, 2, 2]];
  function ions(k) {                                            // [x, y, z, 1 for sodium and 0 for chloride], with the point at the zero
    var n = SIZES[k - 1], out = [], x, y, z;
    for (x = 0; x < n[0]; x++) for (y = 0; y < n[1]; y++) for (z = 0; z < n[2]; z++) out.push([x - (n[0] - 1) / 2, y - (n[1] - 1) / 2, z - (n[2] - 1) / 2, (x + y + z + (k === 1 ? 1 : 0)) % 2]);
    return out;
  }

  function seg(p, q, o, t, look) {                              // a line in space in short pieces, so that a ball hides only what is behind it
    var out = [], k, n = 12, a, b;
    function at(s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * (q[i] - p[i]); }), o); }
    for (k = 0; k < n; k++) {
      a = at(k / n);
      b = at((k + 1) / n);
      out.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
    }
    return out;
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var list = ions(v.pick), other = list.filter(function (p) {
        return list.some(function (q) { return Math.hypot(p[0] + q[0], p[1] + q[1], p[2] + q[2]) < 1e-9 && p[3] !== q[3]; });
      }).length;
      return { other: other, say: v.go < 100 ? (v.go ? "way" : "start") : other ? "wrong" : "move" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: v.pick === 1 ? 66 : v.pick === 2 ? 60 : 96 }, list = ions(v.pick), pieces = [], k = 1 - v.go / 50;
      list.forEach(function (p, i) {
        list.slice(i + 1).forEach(function (q) { if (Math.abs(Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) - 1) < 1e-9) pieces = pieces.concat(seg(p, q, o, t, 'stroke="#CBD5E1" stroke-width="1.3"')); });
        var a = ring([k * p[0], k * p[1], k * p[2]], p[3] ? 0.13 : 0.2, o, t, 'fill="' + (p[3] ? SODIUM : CHLORIDE) + '" stroke="#333" stroke-width="1"');
        a.z += 0.1;
        pieces.push(a, ring(p, p[3] ? 0.17 : 0.24, o, t, 'fill="none" stroke="' + (p[3] ? "#7C3AED" : "#15803D") + '" stroke-width="1.8" stroke-dasharray="4 3"'));
      });
      pieces.push(ring([0, 0, 0], 0.07, o, t, 'fill="#fff" stroke="' + PURPLE + '" stroke-width="2.4"'));
      pieces[pieces.length - 1].z += 3;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
