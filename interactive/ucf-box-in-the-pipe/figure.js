/* T1, chapter 2: the water of one second in a pipe of glass that the reader turns; see figure.yaml. Lengths in metres, widths ten times too large. */
chbFigure("ucf-box-in-the-pipe", (function () {
  var S = chbSpace, W = 440, H = 260, FLOW = 1.25e-4, LONG = 1.8, N = 24, WATER = "#1F6FB8";

  function speed(d) { return FLOW / (Math.PI * d * d / 4e6); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var area = Math.PI * v.d * v.d / 4e6, u = speed(v.d);
      return { area: 1e4 * area, v: u, box: 1000 * area * u, say: v.d < 15 ? "narrow" : v.d > 25 ? "wide" : "middle" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 112, scale: 195 }, r = v.d / 200, all = [], vi = t.lang === "vi";
      var end = LONG / 2 - 0.1, start = end - m.v;
      function at(x, k, s) { var a = 2 * Math.PI * k / N; return S.place([x, s * r * Math.cos(a), s * r * Math.sin(a)], o, true); }
      function face(p, fill, opacity, line, wide, lift) {
        var z = p.reduce(function (a, q) { return a + q.z; }, 0) / p.length;
        all.push({ z: z + (lift || 0), svg: '<polygon points="' + p.map(function (q) { return t.f2(q.x) + "," + t.f2(q.y); }).join(" ") + '" fill="' + fill + '" fill-opacity="' + opacity + '" stroke="' + line + '" stroke-width="' + wide + '"/>' });
      }
      function ring(x, s) { var p = []; for (var k = 0; k < N; k++) p.push(at(x, k, s)); return p; }
      for (var k = 0; k < N; k++) {
        face([at(-LONG / 2, k, 1.06), at(LONG / 2, k, 1.06), at(LONG / 2, k + 1, 1.06), at(-LONG / 2, k + 1, 1.06)], "#9CA3AF", 0.1, "none", 0);
        face([at(start, k, 1), at(end, k, 1), at(end, k + 1, 1), at(start, k + 1, 1)], WATER, 0.3, "none", 0);
      }
      face(ring(start, 1), WATER, 0.3, WATER, 1.2);
      face(ring(end, 1), WATER, 0.55, WATER, 1.6);
      face(ring(-LONG / 2, 1.06), "#9CA3AF", 0.05, "var(--ink, #1a1a1a)", 1.4);
      face(ring(LONG / 2, 1.06), "#9CA3AF", 0.05, "var(--ink, #1a1a1a)", 1.4);
      var a = S.place([start, -r - 0.09, 0], o, true), b = S.place([end, -r - 0.09, 0], o, true), c = S.place([end, r + 0.1, 0], o, true);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += '<line class="axis" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"/>';
      out += '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="2.4" fill="' + WATER + '"/><circle cx="' + t.f2(b.x) + '" cy="' + t.f2(b.y) + '" r="2.4" fill="' + WATER + '"/>';
      out += '<text class="num" x="' + t.f2(c.x) + '" y="' + t.f2(Math.max(11, c.y - 5)) + '" text-anchor="middle">' + (vi ? "vạch mốc" : "the mark") + "</text>";
      out += '<text class="lab" x="' + W / 2 + '" y="' + (H - 26) + '" text-anchor="middle">' + (vi ? "chiều dài: nước đi trong 1 s" : "length: the way of the water in 1 s") + "</text>";
      return out + '<text class="num" x="' + W / 2 + '" y="' + (H - 8) + '" text-anchor="middle">' + (vi ? "bề ngang vẽ to gấp mười lần" : "widths drawn ten times too large") + "</text>";
    },
  };
})());
