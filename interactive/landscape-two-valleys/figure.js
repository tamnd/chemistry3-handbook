/* O1, chapter 7: two valleys and a pass to turn, with a walker. See figure.yaml. In space x goes along x, the height up along y,
   and the other coordinate of the map along -z. */
chbFigure("landscape-two-valleys", (function () {
  var S = chbSpace, W = 420, H = 300, N = 26, M = 14, HILL = "#0F6868", WARM = "#BE123C", BLUE = "#1D4ED8";

  function height(x, s) { return 60 * (x * x - 1) * (x * x - 1) - 10 * (x + 1) + 90 * s * s; }
  function mix(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var on = Math.abs(v.s) < 0.01, x = Math.abs(v.x);
      return { high: height(v.x, v.s), say: !on ? "side" : v.x > -0.08 && v.x < 0.03 ? "pass" : x > 0.97 && x < 1.03 ? "valley" : "way" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 4, scale: 118 }, all = [], i, j, vi = t.lang === "vi";
      function on(x, s) { return S.place([x, 0.0105 * height(x, s) - 0.35, -(0.45 * (1 - x * x) + s - 0.2)], o, true); }
      function pts(q) { return q.map(function (r) { return t.f2(r.x) + "," + t.f2(r.y); }).join(" "); }
      for (i = 0; i < N; i++) {
        for (j = 0; j < M; j++) {
          var x0 = -1.25 + 2.5 * i / N, x1 = -1.25 + 2.5 * (i + 1) / N, s0 = -0.7 + 1.4 * j / M, s1 = -0.7 + 1.4 * (j + 1) / M;
          var q = [on(x0, s0), on(x1, s0), on(x1, s1), on(x0, s1)], h = height((x0 + x1) / 2, (s0 + s1) / 2);
          all.push({ z: (q[0].z + q[1].z + q[2].z + q[3].z) / 4, svg: '<polygon points="' + pts(q) + '" fill="' + HILL + '" fill-opacity="' + t.f2(Math.max(0.06, 0.55 - 0.007 * (h + 20))) + '" stroke="' + HILL + '" stroke-width="0.5"/>' });
        }
      }
      function way(f, hex) {
        var p = [];
        for (i = 0; i <= 50; i++) p.push(f(i / 50));
        return '<polyline fill="none" stroke-width="2.6" style="' + mix("stroke", hex, 82) + '" points="' + pts(p) + '"/>';
      }
      var here = on(v.x, v.s), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += way(function (u) { return on(-1.02 + 2.07 * u, 0); }, WARM) + way(function (u) { return on(v.x, -0.7 + 1.4 * u); }, BLUE);
      out += '<circle class="dot-a" r="5.5" cx="' + t.f2(here.x) + '" cy="' + t.f2(here.y) + '"/>';
      out += '<text class="lab" x="8" y="18" style="' + mix("fill", WARM, 82) + '">' + (vi ? "đường thấp nhất" : "the lowest way") + "</text>";
      out += '<text class="lab" x="8" y="36" style="' + mix("fill", BLUE, 82) + '">' + (vi ? "sang bên" : "beside the way") + "</text>";
      return out;
    }
  };
})());
