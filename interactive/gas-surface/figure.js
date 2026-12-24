/* F1, chapter 6: the pressure of one mole of ideal gas over temperature and volume, with two cuts, to turn; see figure.yaml.
   In space the temperature goes along x, the pressure up along y, and the volume along -z. The colours are those of the
   chapter (figs/F1/_f1_06.py), mixed with the ink of the page. */
chbFigure("gas-surface", (function () {
  var S = chbSpace, W = 420, H = 320, R = 0.08314462618, TOP = 3.5, N = 10;
  var SURF = "#4C7391", HOLD_V = "#B3471B", HOLD_T = "#0F6868";

  function p(t, v) { return R * t / v; }
  function at(t, v, z) { return [(t - 300) / 100, 1.5 * z / TOP - 0.75, -(v - 20) / 10]; }
  function mix(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  // How much smaller the picture must be so that every number at the edge stays inside. pts has [x, y, z, half width, half height] with the last two on the page; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o, true), x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, (room[0] - a[3]) / Math.max(-x, 1), (room[1] - a[3]) / Math.max(x, 1), (room[2] - a[4]) / Math.max(-y, 1), (room[3] - a[4]) / Math.max(y, 1));
    }, 1);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var h = p(v.T, v.V);
      return { p: h, slopeT: 1000 * h / v.T, slopeV: -1000 * h / v.V,
        say: v.tilt >= 80 ? "above" : v.V <= 13 ? "narrow" : v.V >= 27 ? "wide" : "middle" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 6, scale: 86 }, all = [], vi = t.lang === "vi", i, j;
      o.scale *= fit([at(200, 33, 0), at(300, 33, 0), at(400, 33, 0), at(180, 10, 0), at(180, 20, 0), at(180, 30, 0), at(400, 30, TOP)].map(function (q) { return q.concat(18, 14); }), o, [210, 210, 166, 160]);
      function place(a, b, z) { return S.place(at(a, b, z), o, true); }
      function pts(q) { return q.map(function (r) { return t.f2(r.x) + "," + t.f2(r.y); }).join(" "); }
      function flat(a, b, look) { return '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>"; }
      function word(q, s, dy) { return '<text class="num" text-anchor="middle" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + (dy || 4)) + '">' + s + "</text>"; }
      function cut(f, hex) {
        var last = f(0), next, k;
        for (k = 1; k <= 40; k++) {
          next = f(k / 40);
          all.push({ z: (last.z + next.z) / 2 + 0.06, svg: flat(last, next, 'stroke-width="3" stroke-linecap="round" stroke="' + hex + '" style="' + mix("stroke", hex, 82) + '"') });
          last = next;
        }
      }
      for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
          var a = 200 + 20 * i, b = 10 + 2 * j, q = [place(a, b, p(a, b)), place(a + 20, b, p(a + 20, b)), place(a + 20, b + 2, p(a + 20, b + 2)), place(a, b + 2, p(a, b + 2))];
          var share = p(a + 10, b + 1) / TOP;
          all.push({ z: (q[0].z + q[1].z + q[2].z + q[3].z) / 4, svg: '<polygon points="' + pts(q) + '" fill="' + SURF + '" fill-opacity="' + t.f2(0.12 + 0.5 * share) + '" stroke="' + SURF + '" stroke-width="0.7"/>' });
        }
      }
      cut(function (s) { var a = 200 + 200 * s; return place(a, v.V, p(a, v.V)); }, HOLD_V);
      cut(function (s) { var b = 10 + 20 * s; return place(v.T, b, p(v.T, b)); }, HOLD_T);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', c = [place(200, 10, 0), place(400, 10, 0), place(400, 30, 0), place(200, 30, 0)];
      for (i = 0; i < 4; i++) out += flat(c[i], c[(i + 1) % 4], 'class="axis"');
      if (v.tilt < 80) {
        out += flat(c[2], place(400, 30, TOP), 'class="axis"');
        [1, 2, 3].forEach(function (z) { var q = place(400, 30, z); out += '<circle class="fill-ink" r="1.6" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '"/>' + word({ x: q.x - 10, y: q.y }, z); });
        out += word(place(400, 30, TOP), "bar", -5);
      }
      [200, 300, 400].forEach(function (a) { out += word(place(a, 33, 0), a + (a === 300 ? " K" : "")); });
      [10, 20, 30].forEach(function (b) { out += word(place(180, b, 0), b + (b === 20 ? " L" : "")); });
      out += S.paint(all);
      var here = place(v.T, v.V, m.p);
      out += '<circle class="dot-a" r="4.5" cx="' + t.f2(here.x) + '" cy="' + t.f2(here.y) + '"/>';
      out += '<text class="lab" x="8" y="18" style="' + mix("fill", HOLD_V, 82) + '">' + (vi ? "giữ V" : "V held") + '</text><text class="lab" x="8" y="36" style="' + mix("fill", HOLD_T, 82) + '">' + (vi ? "giữ T" : "T held") + "</text>";
      return out;
    }
  };
})());
