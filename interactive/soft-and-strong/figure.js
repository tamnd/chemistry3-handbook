/* S14, chapter 11: two layers of graphite, and the reader pushes the upper one; the numbers are in figure.yaml. The still twin is
   figs/S14/s14-11-soft-and-strong.py. */
chbFigure("soft-and-strong", (function () {
  var S = chbSpace, W = 420, H = 290, FLAT = 142.26, GAP = 335.55, RING = FLAT * Math.sqrt(3), UP = "#0F6868", LOW = "#30363D", RED = "#BE123C", MID = 2.5;   // the pivot is the middle of the way
  // one layer, 4 rings wide and 2 deep, with its middle at 0: places in units of 100 pm, and the pairs that share a line
  var LAYER = (function () {
    var w = RING / 100, d = FLAT / 100, p = [], links = [], i, j;
    [[0, 0], [1, 1]].forEach(function (row) {
      for (i = 0; i < 4; i++) {
        var x = (i - 1.75 + 0.5 * row[1]) * w, z = (row[0] - 0.5) * 1.5 * d;
        [30, 90, 150, 210, 270, 330].forEach(function (a) {
          var q = [x + d * Math.cos(a * Math.PI / 180), z + d * Math.sin(a * Math.PI / 180)];
          if (!p.some(function (o) { return Math.hypot(o[0] - q[0], o[1] - q[1]) < 0.1; })) p.push(q);
        });
      }
    });
    for (i = 0; i < p.length; i++) for (j = i + 1; j < p.length; j++) if (Math.abs(Math.hypot(p[i][0] - p[j][0], p[i][1] - p[j][1]) - d) < 0.05) links.push([i, j]);
    return { p: p, links: links };
  })();
  function at(k, push) { return LAYER.p.map(function (q) { return [q[0] - MID + (k ? push / 100 : 0), (k - 0.5) * GAP / 100, q[1]]; }); }
  function far(a, b) { return 100 * Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var up = at(1, v.push), low = at(0, 0), line = LAYER.links[0];
      return { bond: far(up[line[0]], up[line[1]]), gap: 100 * (up[0][1] - low[0][1]), rings: v.push / RING, say: v.push ? "slid" : "start" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 19.5 }, parts = [], f2 = t.f2;
      [0, 1].forEach(function (k) {
        var p = at(k, v.push).map(function (q) { return S.place(q, o, true); }), tone = k ? UP : LOW;
        LAYER.links.forEach(function (b) {
          var a = p[b[0]], e = p[b[1]];
          parts.push({ z: (a.z + e.z) / 2, svg: '<line x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(e.x) + '" y2="' + f2(e.y) + '" stroke="' + tone + '" stroke-width="3"/>' });
        });
        p.forEach(function (a) { parts.push({ z: a.z + 0.01, svg: '<circle cx="' + f2(a.x) + '" cy="' + f2(a.y) + '" r="' + 4.5 + '" fill="' + tone + '" stroke="#fff"/>' }); });
      });
      // the arrow at the left end spans the gap
      var a = S.place([-5.7 - MID, -GAP / 200, 0], o, true), b = S.place([-5.7 - MID, GAP / 200, 0], o, true);
      parts.push({ z: -99, svg: '<line x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(b.x) + '" y2="' + f2(b.y) + '" stroke="' + RED + '" stroke-width="2"/>' +
        [a, b].map(function (e) { return '<circle cx="' + f2(e.x) + '" cy="' + f2(e.y) + '" r="3" fill="' + RED + '"/>'; }).join("") });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
