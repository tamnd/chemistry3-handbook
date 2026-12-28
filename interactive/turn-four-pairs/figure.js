/* B3, chapter 2: four pairs as plates, 3.32 angstroms and 34.3 degrees from one to the next, with the outline of the flat bases and with the phosphates 9 angstroms from
   the axis; see figure.yaml. The axis goes up. Behind, plates, in front: this is the order of painting. The still twin is figs/B3/b3-02-a-stack-of-plates.py. */
chbFigure("turn-four-pairs", (function () {
  var S = chbSpace, W = 440, H = 340, RISE = 3.32, TWIST = 34.3, THICK = 2.9, DARK = "#1E3A8A", PALE = "#6D8FD8", BALL = "#C2410C", ARM = "#94A3B8";
  var RING = [[-2.89, 2.36], [-1.84, -4.54], [-1.68, -4.93], [-0.41, -5.46], [-0.02, -5.62], [0.37, -5.46], [1.5, -4.73], [1.66, -4.34], [2.49, -2.12], [2.16, 0.91], [1.42, 3.97], [1.26, 4.36], [0.41, 5.35], [0.02, 5.51], [-1.29, 5.1], [-1.68, 4.94], [-2.73, 2.75]];
  function about(x, y, k, z) {
    var a = TWIST * k * Math.PI / 180;
    return [x * Math.cos(a) - y * Math.sin(a), RISE * (k - 1.5) + z, -(x * Math.sin(a) + y * Math.cos(a))];
  }
  function ball(k, s) { var a = (180 - 95 * s) * Math.PI / 180; return about(9 * Math.cos(a), 9 * Math.sin(a), k, 1.9 * s); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var along = 90 - Math.abs(v.tilt);
      return { along: along, say: along <= 15 ? "above" : along >= 75 ? (v.show ? "plates" : "side") : "between" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 285, cy: 168, scale: 13 }, all = [];
      function at(p) { return S.place(p, o, true); }
      function poly(q, fill, edge, w, z) {
        all.push({ z: z, svg: '<polygon points="' + q.map(function (a) { return f2(a.x) + "," + f2(a.y); }).join(" ") + '" fill="' + fill + '" stroke="' + edge + '" stroke-width="' + w + '" stroke-linejoin="round"/>' });
      }
      function rod(a, b, ink, w) {
        var p = at(a), q = at(b), z = (p.z + q.z) / 2, d = '<line x1="' + f2(p.x) + '" y1="' + f2(p.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '" stroke-linecap="round" ';
        all.push({ z: (z > 0 ? 1e6 : -1e6) + z, svg: d + 'stroke="#FFFFFF" stroke-width="' + (w + 2.5) + '"/>' + d + 'stroke="' + ink + '" stroke-width="' + w + '"/>' });
      }
      var up = at([0, 1, 0]).z >= at([0, 0, 0]).z ? 1 : -1;
      for (var k = 0; k < 4; k++) {
        var low = RING.map(function (p) { return at(about(p[0], p[1], k, -THICK / 2)); }), high = RING.map(function (p) { return at(about(p[0], p[1], k, THICK / 2)); });
        var base = 1000 * up * (k - 1.5), dark = k % 2 === 0;
        RING.forEach(function (_, j) {
          var i = (j + 1) % RING.length, q = [low[j], low[i], high[i], high[j]], z = (q[0].z + q[1].z + q[2].z + q[3].z) / 4;
          poly(q, dark ? "#5669A6" : "#92ABE2", dark ? "#5669A6" : "#92ABE2", 0.8, base + z);
        });
        poly(up > 0 ? high : low, dark ? "#A9B4D4" : "#C8D4F1", dark ? DARK : PALE, 1.6, base + 200);
        var a = at(about(-2, 0, k, up * THICK / 2)), b = at(about(1.7, 0, k, up * THICK / 2));
        all.push({ z: base + 201, svg: '<line x1="' + f2(a.x) + '" y1="' + f2(a.y) + '" x2="' + f2(b.x) + '" y2="' + f2(b.y) + '" stroke="' + (dark ? DARK : PALE) + '" stroke-width="1.4"/>' });
      }
      if (!v.show) [1, -1].forEach(function (s) {
        for (var k = 0; k < 4; k++) {
          var p = ball(k, s), q = at(p);
          rod(p, about(-1.6, 4.9 * s, k, 0), ARM, 3);
          if (k < 3) rod(p, ball(k + 1, s), s > 0 ? DARK : PALE, 4.5);
          all.push({ z: (q.z > 0 ? 1e6 : -1e6) + q.z + 3, svg: '<circle cx="' + f2(q.x) + '" cy="' + f2(q.y) + '" r="8.5" fill="' + BALL + '" stroke="#7C2D12" stroke-width="1"/>' });
        }
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [["#5669A6", vi ? "một cặp base" : "a pair"], ["#92ABE2", vi ? "cặp kế tiếp" : "the next one"], [BALL, "phosphate"]].slice(0, v.show ? 2 : 3).forEach(function (e, k) {
        out += '<rect x="12" y="' + (14 + 22 * k) + '" width="16" height="12" fill="' + e[0] + '"/><text class="lab" x="35" y="' + (24 + 22 * k) + '">' + e[1] + "</text>";
      });
      return out + '<line class="axis" x1="12" y1="312" x2="' + f2(12 + 10 * o.scale) + '" y2="312"/><text class="lab" x="12" y="330">1 nm</text>';
    },
  };
})());
