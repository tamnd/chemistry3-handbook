/* O1, chapter 9: the two forms of 1-bromo-4-tert-butylcyclohexane as ideal chairs, with the angle between C-Br and the C-H bonds next door.
   In space y is the way up. */
chbFigure("ring-with-a-lock", (function () {
  var S = chbSpace, W = 440, H = 250, B = 1.53, CH = 1.09, CBR = 1.95, R = Math.sqrt(8 / 9), GO = "#7C3AED", BR = "#B45309";
  function ring() {
    var out = [], k, a, s, u;
    for (k = 0; k < 6; k += 1) {
      a = 60 * k * Math.PI / 180; s = k % 2 === 0 ? 1 : -1; u = [Math.cos(a), 0, -Math.sin(a)];
      out.push({ at: [B * R * u[0], B * s / 6, B * R * u[2]], s: s, up: [0, s, 0], out: [R * u[0], -s / 3, R * u[2]] });
    }
    return out;
  }
  function minus(p, q) { return [p[0] - q[0], p[1] - q[1], p[2] - q[2]]; }
  function dot(p, q) { return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]; }
  function cross(p, q) { return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]; }
  /* the angle between the bond d at the corner p and the bond e at the corner q, seen along p-q, 0 to 180 degrees */
  function twist(p, d, q, e) {
    var b = minus(q.at, p.at), m = cross(d, b), n = cross(e, b);
    return Math.acos(Math.max(-1, Math.min(1, dot(m, n) / Math.sqrt(dot(m, m) * dot(n, n))))) * 180 / Math.PI;
  }
  function hydrogens(r, form) {                                        /* every C-H bond next door, with its angle to C-Br */
    var d = form === 1 ? r[0].up : r[0].out, all = [];
    [1, 5].forEach(function (k) { ["up", "out"].forEach(function (w) { all.push({ k: k, w: w, a: twist(r[0], d, r[k], r[k][w]) }); }); });
    return all;
  }
  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, radius on the page]; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), r = p.f * a[3], x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, (room[0] - r) / Math.max(-x, 1), (room[1] - r) / Math.max(x, 1), (room[2] - r) / Math.max(-y, 1), (room[3] - r) / Math.max(y, 1));
    }, 1);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var h = hydrogens(ring(), v.form), best = Math.max.apply(null, h.map(function (x) { return x.a; }));
      return { best: best, n: h.filter(function (x) { return x.a > 175; }).length, say: v.form === 1 ? "cis" : "trans" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 216, cy: 128, scale: 36 }, r = ring(), all = [], open = hydrogens(r, v.form);
      function along(c, d, len) { return [0, 1, 2].map(function (i) { return c.at[i] + len * d[i]; }); }
      o.scale *= fit([along(r[0], v.form === 1 ? r[0].up : r[0].out, CBR).concat(15), along(r[3], r[3].out, 1.9).concat(25)], o, [214, 222, 126, 120]);
      function ln(p, q, color, w, r1, r2) {                            /* from the edge of one ball to the edge of the other */
        var d = minus(q, p), len = Math.sqrt(dot(d, d)), cut = function (s) { return S.place([0, 1, 2].map(function (i) { return p[i] + s * d[i]; }), o); };
        var a = cut(r1 / o.scale / len), b = cut(1 - r2 / o.scale / len);
        all.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + color + '" stroke-width="' + w + '" stroke-linecap="round"/>' });
      }
      function ball(p, rad, fill, ink, word, size) {
        var a = S.place(p, o);
        all.push({ z: a.z + 0.05, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(rad * a.f) + '" fill="' + fill + '"/><text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 0.36 * size) + '" text-anchor="middle" font-size="' + size + '" fill="' + ink + '">' + word + "</text>" });
      }
      r.forEach(function (c, k) {
        ln(c.at, r[(k + 1) % 6].at, "currentColor", 3, 8, 8);
        ball(c.at, 8, "#B9BEC6", "#1F2328", "", 10);
        ["up", "out"].forEach(function (w) {
          var br = k === 0 && w === (v.form === 1 ? "up" : "out"), bulk = k === 3 && w === "out", goes, p;
          if (!br && !bulk && k !== 1 && k !== 5) { return; }          /* the other hydrogen atoms would only hide the ones that matter */
          goes = open.some(function (h) { return h.k === k && h.w === w && h.a > 175; });
          p = along(c, c[w], br ? CBR : bulk ? 1.9 : CH);
          ln(c.at, p, br ? BR : goes ? GO : "currentColor", br || goes ? 3.4 : 2, 8, br ? 15 : bulk ? 25 : 9);
          if (br) { ball(p, 15, BR, "#FFFFFF", "Br", 13); } else if (bulk) { ball(p, 25, "#3A3D42", "#FFFFFF", "C(CH₃)₃", 11); } else { ball(p, 9, goes ? GO : "#FFFFFF", goes ? "#FFFFFF" : "#1F2328", "H", 11); }
        });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
    },
  };
})());
