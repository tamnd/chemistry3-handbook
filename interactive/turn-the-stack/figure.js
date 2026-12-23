/* S14, chapter 8: up to three packed layers of 19 balls that the reader turns. The marked ball is the one in the middle of the
   newest layer but one, and the figure counts the balls that touch it. The numbers are in figure.yaml. The still twin is
   figs/S14/s14-08-stack-three-layers.py. */
chbFigure("turn-the-stack", (function () {
  var S = chbSpace, W = 420, H = 320, UP = Math.sqrt(2 / 3), COLOUR = ["#D08A54", "#AEB8C2", "#E3CB7C"], EDGE = ["#7A3F16", "#4B5563", "#7A6218"], MARK = "#BE123C";
  function layer(k, kind) {                                          /* 19 places, moved to the hollows of the kind 0, 1 or 2 */
    var out = [], i, j;
    for (i = -2; i <= 2; i++) for (j = -2; j <= 2; j++) if (Math.abs(i + j) <= 2) out.push([i + j / 2 + (kind - 1) * 0.5, k * UP, Math.sqrt(3) / 2 * j + (kind - 1) * Math.sqrt(3) / 6, k]);
    return out;
  }
  function stack(v) {
    var out = [];
    for (var k = 0; k < v.layers; k++) out = out.concat(layer(k, k === 2 && v.way === 1 ? 0 : k));
    return out;
  }
  function gap(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function marked(v, all) {                                          /* the ball in the middle of layer 1, or of layer 2 when it is there */
    return all[v.layers === 1 ? 9 : 19 + 9];
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var all = stack(v), m = marked(v, all), n = 0;
      all.forEach(function (p) { if (Math.abs(gap(p, m) - 1) < 1e-6) n++; });
      return { touch: n, say: v.layers === 1 ? "one" : v.layers === 2 ? "two" : v.way === 1 ? "first" : "second" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 4, scale: 58 }, all = stack(v), mid = marked(v, all), lift = (v.layers - 1) * UP / 2, parts = [];
      all.forEach(function (p) {
        var a = S.place([p[0], p[1] - lift, p[2]], o, true), r = o.scale * a.f * (v.small ? 0.24 : 0.5), hit = p === mid, near = Math.abs(gap(p, mid) - 1) < 1e-6;
        parts.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r) + '" fill="' + (hit ? MARK : COLOUR[p[3]]) + '" fill-opacity="' + (v.small && !hit && !near ? 0.35 : 1) +
          '" stroke="' + EDGE[p[3]] + '" stroke-width="' + (near && v.small ? 2.6 : 1) + '"/>' });
        if (near && v.small) {
          var b = S.place([mid[0], mid[1] - lift, mid[2]], o, true);
          parts.push({ z: Math.min(a.z, b.z) - 0.01, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="' + MARK + '" stroke-width="2" style="stroke:color-mix(in srgb, ' + MARK + ' 76%, var(--ink, #1a1a1a))"/>' });
        }
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
