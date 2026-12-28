/* Q2, chapter 5: one pass, seen from all sides. See figure.yaml. The still twin is figs/Q2/q2-05-pass-from-two-sides.py. */
chbFigure("pass-from-two-sides", (function () {
  var S = chbSpace, W = 440, H = 300, N = 16, RED = "#BE123C", GREEN = "#166534";
  function put(x, y, up, o) { return S.place([x, 1.15 * (y * y - x * x) / 2 + up, -y], o, true); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function shade(z) {
    var a = [147, 197, 253], b = [239, 246, 255], w = z + 0.5;
    return "rgb(" + a.map(function (x, k) { return Math.round(x + w * (b[k] - x)); }).join(",") + ")";
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var c = Math.abs(Math.cos(v.turn * Math.PI / 180));
      return { driver: -v.s * v.s / 2, walker: v.s * v.s / 2, say: v.tilt > 60 ? "map" : c > 0.9 ? "top" : c < 0.44 ? "bottom" : "both" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 12, scale: 96 }, all = [], i, j, vi = t.lang === "vi";
      for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
        var x = -1 + 2 * i / N, y = -1 + 2 * j / N, d = 2 / N, z = 0;
        var c = [[x, y], [x + d, y], [x + d, y + d], [x, y + d]].map(function (p) { var q = put(p[0], p[1], 0, o); z += q.z / 4; return t.f2(q.x) + "," + t.f2(q.y); });
        all.push({ z: z, svg: '<polygon points="' + c.join(" ") + '" fill="' + shade(((y + d / 2) * (y + d / 2) - (x + d / 2) * (x + d / 2)) / 2) + '" stroke="#3B82F6" stroke-opacity="0.5" stroke-width="0.5"/>' });
      }
      function way(color, f) {
        for (var k = 0; k < 20; k++) {
          var a = f(-1 + k / 10), b = f(-0.9 + k / 10), p = put(a[0], a[1], 0.012, o), q = put(b[0], b[1], 0.012, o);
          all.push({ z: (p.z + q.z) / 2 + 0.09, svg: '<line stroke-width="3.4" stroke-linecap="round" stroke="' + color + '" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        }
      }
      way(RED, function (s) { return [s, 0]; });
      way(GREEN, function (s) { return [0, s]; });
      [[v.s, 0, RED], [0, v.s, GREEN]].forEach(function (p) {
        var q = put(p[0], p[1], 0.05, o);
        all.push({ z: q.z + 0.14, svg: '<circle r="7" stroke="#ffffff" stroke-width="1.4" fill="' + p[2] + '" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '"/>' });
      });
      // what the land hides is drawn once more, thin and pale, on top
      var seen = "";
      [[RED, 1, 0], [GREEN, 0, 1]].forEach(function (w) {
        var d = [];
        for (var k = 0; k <= 20; k++) { var q = put(w[1] * (k / 10 - 1), w[2] * (k / 10 - 1), 0.012, o); d.push(t.f2(q.x) + " " + t.f2(q.y)); }
        var p = put(w[1] * v.s, w[2] * v.s, 0.05, o);
        seen += '<path fill="none" stroke-width="1.8" stroke-dasharray="4 4" stroke="' + w[0] + '" stroke-opacity="0.6" d="M' + d.join("L") + '"/><circle r="7" fill="none" stroke-width="1.6" stroke="' + w[0] + '" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '"/>';
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all) + seen;
      out += "<circle " + ink("fill", RED) + ' r="6" cx="16" cy="18"/>' + text(28, 23, vi ? "người lái xe trên đường" : "driver on the road", "start");
      out += "<circle " + ink("fill", GREEN) + ' r="6" cx="16" cy="38"/>' + text(28, 43, vi ? "người đi bộ trên sống núi" : "walker on the ridge", "start");
      return out;
    },
  };
})());
