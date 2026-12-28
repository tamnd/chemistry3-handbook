/* F1, chapter 6: the sheet of the pressure of a gas and the flat tile that touches it, to turn and to look at through a lens;
   see figure.yaml. In space the temperature goes along x, the pressure up along y, and the volume along -z. */
chbFigure("flat-tile", (function () {
  var S = chbSpace, W = 420, H = 300, R = 0.08314462618, N = 6;
  var SURF = "#4C7391", TILE = "#8A6100", P0 = R * 300 / 20;

  function p(t, v) { return R * t / v; }
  function flat(t, v) { return P0 + (R / 20) * (t - 300) - (P0 / 20) * (v - 20); }
  function mix(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = 300 + 10 * v.s, b = 20 + v.s, tile = 1000 * (flat(a, b) - P0), sheet = 1000 * (p(a, b) - P0);
      return { tile: tile, sheet: sheet, extra: 100 * (tile / sheet - 1), say: v.s >= 6 ? "large" : v.s > 1.5 ? "medium" : "small" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 92 }, all = [], vi = t.lang === "vi", i, j;
      var low = flat(300, 20 + v.s), high = p(300 + 10 * v.s, 20);
      function place(a, b, z) { return S.place([2 * a - 1, 1.5 * (z - low) / (high - low) - 0.75, 1 - 2 * b], o, true); }
      function on(f, a, b) { return place(a, b, f(300 + 10 * v.s * a, 20 + v.s * b)); }
      function pts(q) { return q.map(function (r) { return t.f2(r.x) + "," + t.f2(r.y); }).join(" "); }
      function piece(f, hex, opacity, line, back) {
        for (i = 0; i < N; i++) {
          for (j = 0; j < N; j++) {
            var a = i / N, b = j / N, d = 1 / N, q = [on(f, a, b), on(f, a + d, b), on(f, a + d, b + d), on(f, a, b + d)];
            all.push({ z: (q[0].z + q[1].z + q[2].z + q[3].z) / 4 + back, svg: '<polygon points="' + pts(q) + '" fill="' + hex + '" fill-opacity="' + opacity + '" stroke="' + hex + '" stroke-width="' + line + '"/>' });
          }
        }
      }
      function word(q, s, dy, hex) { return '<text class="lab" text-anchor="middle" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + dy) + '"' + (hex ? ' style="' + mix("fill", hex, 82) + '"' : "") + ">" + s + "</text>"; }
      piece(flat, TILE, 0.4, 0.15, -0.01);
      piece(p, SURF, 0.45, 0.8, 0.01);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      var start = on(p, 0, 0), up = on(p, 1, 1), down = on(flat, 1, 1);
      out += '<line class="axis" stroke-width="2.5" x1="' + t.f2(up.x) + '" y1="' + t.f2(up.y) + '" x2="' + t.f2(down.x) + '" y2="' + t.f2(down.y) + '"/>';
      out += '<circle class="dot-a" r="4.5" cx="' + t.f2(start.x) + '" cy="' + t.f2(start.y) + '"/>' + word(start, "300 K, 20 L", -10);
      out += '<text class="lab" x="8" y="18" style="' + mix("fill", SURF, 82) + '">' + (vi ? "mặt cong" : "sheet") + '</text><text class="lab" x="8" y="36" style="' + mix("fill", TILE, 82) + '">' + (vi ? "miếng phẳng" : "flat tile") + "</text>";
      out += word({ x: W / 2, y: H - 10 }, "+" + 10 * v.s + " K, +" + v.s + " L", 0);
      return decimals(out, t);
    }
  };
})());
