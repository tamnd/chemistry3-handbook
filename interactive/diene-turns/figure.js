/* O1, chapter 11: the middle bond of buta-1,3-diene turns; see figure.yaml. `chb model buta-1-3-diene` prints the places. */
chbFigure("diene-turns", (function () {
  var S = chbSpace, W = 420, H = 250, FIRST = "#0F6868", SECOND = "#BE123C", UP = [0, 0, 1];
  var DIENE = { atoms: [["C", 1.828, -0.131, 0.0], ["C", 0.6, 0.4, 0.0], ["C", -0.6, -0.4, 0.0], ["C", -1.828, 0.131, 0.0],
      ["H", 1.995, -1.204, 0.0], ["H", 2.705, 0.509, 0.0], ["H", 0.492, 1.482, 0.0], ["H", -0.492, -1.482, 0.0],
      ["H", -1.995, 1.204, 0.0], ["H", -2.705, -0.509, 0.0]],
    bonds: [[0, 1, 2], [1, 2, 1], [2, 3, 2], [0, 4, 1], [0, 5, 1], [1, 6, 1], [2, 7, 1], [3, 8, 1], [3, 9, 1]] };
  var HALF = [3, 7, 8, 9];                       // carbon 4 and the hydrogen atoms at carbon atoms 3 and 4
  // The shadow of an egg on the page is an ellipse. It comes from the three half axes, each one seen from the eye.
  function egg(mid, axes, hex, dark, o, f2) {
    var q = S.place(mid, o), a = 0, b = 0, c = 0;
    axes.forEach(function (v) { var w = S.view(v, o.turn, o.tilt); a += w[0] * w[0]; b += w[0] * w[1]; c += w[1] * w[1]; });
    var h = (a + c) / 2, d = Math.hypot((a - c) / 2, b), r = o.scale * q.f, deg = -Math.atan2(2 * b, a - c) * 90 / Math.PI;
    return { z: q.z, svg: '<ellipse cx="0" cy="0" rx="' + f2(r * Math.sqrt(h + d)) + '" ry="' + f2(r * Math.sqrt(Math.max(0, h - d))) +
      '" transform="translate(' + f2(q.x) + " " + f2(q.y) + ") rotate(" + f2(deg) + ')" fill="' + hex + '" fill-opacity="' + f2(dark) +
      '" stroke="' + hex + '" stroke-opacity="' + f2(Math.min(1, 1.6 * dark)) + '"/>' };
  }
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function mul(a, k) { return [a[0] * k, a[1] * k, a[2] * k]; }
  function add(a, b) { return sub(a, mul(b, -1)); }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { return mul(a, 1 / Math.hypot(a[0], a[1], a[2])); }
  // One pi cloud over the bond from a to b: an egg on each side, in the direction up.
  function cloud(a, b, up, hex, dark, o, f2) {
    var w = sub(b, a), n = unit(w), half = Math.hypot(w[0], w[1], w[2]) / 2 + 0.4;
    return [1, -1].map(function (k) {
      return egg(add(mul(add(a, b), 0.5), mul(up, 0.85 * k)), [mul(n, half), mul(cross(n, up), 0.4), mul(up, 0.42)], hex, dark, o, f2);
    });
  }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  // The vector v after a turn about the unit vector u.
  function about(v, u, q) {
    return add(add(mul(v, Math.cos(q)), mul(cross(u, v), Math.sin(q))), mul(u, dot(u, v) * (1 - Math.cos(q))));
  }
  function shape(angle) {
    var p = DIENE.atoms.map(function (a) { return a.slice(1); }), a = p[1], u = unit(sub(p[2], a)), q = (angle - 180) * Math.PI / 180;
    HALF.forEach(function (i) { p[i] = add(a, about(sub(p[i], a), u, q)); });
    return { p: p, up: about(UP, u, q) };
  }

  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, radius]; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), r = o.scale * p.f * a[3], x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, room[0] / Math.max(r - x, 1), room[1] / Math.max(r + x, 1), room[2] / Math.max(r - y, 1), room[3] / Math.max(r + y, 1));
    }, 1);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = shape(v.angle).p, d = sub(p[3], p[0]), over = v.angle === 90 ? 0 : 100 * Math.abs(Math.cos(v.angle * Math.PI / 180));
      return { overlap: over, ends: Math.hypot(d[0], d[1], d[2]),
        say: v.angle === 180 ? "zigzag" : v.angle === 0 ? "hook" : v.angle === 90 ? "crossed" : over > 49.9 ? "much" : "little" };
    },
    draw: function (v, m, t) {
      var s = shape(v.angle), o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 47 }, p = s.p;
      o.scale *= fit(p.map(function (a) { return a.concat(0.36); }), o, [208, 208, 123, 123]);
      var M = { bonds: DIENE.bonds, atoms: DIENE.atoms.map(function (a, i) { return [a[0]].concat(p[i]); }) };
      var parts = S.molecule(M, o, t.f2).concat(cloud(p[0], p[1], UP, FIRST, 0.34, o, t.f2), cloud(p[2], p[3], s.up, SECOND, 0.34, o, t.f2));
      if (m.overlap > 1) {                       // the cloud over the middle bond fades with the overlap
        var mid = unit(add(UP, mul(s.up, dot(UP, s.up) < 0 ? -1 : 1)));
        parts = parts.concat(cloud(p[1], p[2], mid, "#6D5BA8", 0.34 * m.overlap / 100, o, t.f2));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
