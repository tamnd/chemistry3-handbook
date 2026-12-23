/* E1, chapter 2: two chains of a curl that somebody pulls, dry, wet, and wet after a perm; see figure.yaml. The angles belong to
   the drawing. The still picture is figs/E1/e1-02-pull-the-curl.py. */
chbFigure("pull-the-curl", (function () {
  var W = 400, H = 230, N = 9, LONG = 240, GAP = 46, CHAIN = "#92602F", WATER = "#0284C7", PULL = "#BE123C";
  var END = [100, 20, 80], NAMES = ["dry", "wet", "perm"], LINKS = [1, 4, 7];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.state - 1;
      return { bars: k === 0 ? N : 0, links: k === 2 ? LINKS.length : 0, bend: 100 - (100 - END[k]) * v.pull / 100, say: NAMES[k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = m.bend * Math.PI / 180, r = LONG / a, out = [], k, d, p, q, u, rise = r * (1 - Math.cos(a / 2));
      var top = 104 - rise / 2;
      function spot(s, off) {
        var b = a * (s - 0.5);
        return [W / 2 + (r + off) * Math.sin(b), top + r - (r + off) * Math.cos(b)];
      }
      function line(p, q, colour, wide) {
        return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" stroke="' + colour + '" stroke-width="' + wide + '"/>';
      }
      function ball(p, r, fill) {
        return '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + r + '" fill="' + fill + '" stroke="#1a1a1a" stroke-width="0.8"/>';
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      if (v.state > 1) { out.push('<rect x="0" y="0" width="' + W + '" height="' + H + '" fill="' + WATER + '" fill-opacity="0.14"/>'); }
      for (k = 0; k < N; k++) {
        u = (k + 0.5) / N;
        if (m.links && LINKS.indexOf(k) >= 0) {
          out.push(line(spot(u, -GAP / 2), spot(u, GAP / 2), "#A16207", 2.5), ball(spot(u, -7), 7.5, "#FACC15"), ball(spot(u, 7), 7.5, "#FACC15"));
        } else if (m.bars) {
          out.push('<g class="stick">' + line(spot(u, -GAP / 2 + 7), spot(u, GAP / 2 - 7), "currentColor", 4) + "</g>");
        } else {
          p = spot(u, 0);
          out.push(ball([p[0] - 6, p[1] + 4], 3, "#FFFFFF"), ball([p[0] + 6, p[1] + 4], 3, "#FFFFFF"), ball(p, 5, "#C30503"));
        }
      }
      for (d = -1; d < 2; d += 2) {
        p = [];
        for (k = 0; k <= 30; k++) { q = spot(k / 30, d * GAP / 2); p.push(t.f2(q[0]) + " " + t.f2(q[1])); }
        out.push('<path d="M' + p.join("L") + '" fill="none" stroke="' + CHAIN + '" stroke-width="7" stroke-linecap="round"/>');
      }
      if (v.pull > 0) {
        d = 8 + 0.4 * v.pull;
        [1, -1].forEach(function (s) {
          var x = W / 2 + s * 150, y = 206;
          out.push(line([x - s * d, y], [x, y], PULL, 3), '<path d="M' + t.f2(x + s * 9) + " " + y + "L" + t.f2(x - s * 2) + " " + (y - 6) + "V" + (y + 6) + 'Z" fill="' + PULL + '"/>');
        });
        out.push('<text class="lab" x="' + W / 2 + '" y="210" text-anchor="middle">' + (vi ? "kéo" : "pull") + "</text>");
      }
      return out.join("");
    },
  };
})());
