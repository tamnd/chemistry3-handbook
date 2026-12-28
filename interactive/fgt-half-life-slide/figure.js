/* T6, chapter 13: activity and conversion of a tube on each day of a year, for one half-life and one amount of catalyst. See figure.yaml. */
chbFigure("fgt-half-life-slide", (function () {
  var W = 440, H = 280, L = 46, R = 352, TOP = 30, FOOT = 224;
  var LIVE = "stroke:color-mix(in srgb, #2B7A3D 78%, var(--ink, #1a1a1a))", TUBE = "stroke:color-mix(in srgb, #C2570C 78%, var(--ink, #1a1a1a))";
  function left(t, h) { return Math.pow(2, -t / h); }
  function done(t, v) { return 1 - Math.exp(-v.catalyst * left(t, v.half)); }
  function px(t) { return L + (R - L) * t / 365; }
  function py(x) { return FOOT - (FOOT - TOP) * x; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = done(365, v) / done(0, v);
      return { activity: left(100, v.half), day: done(100, v), year: done(365, v), say: r > 0.85 ? "holds" : r > 0.4 ? "fades" : "gone" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], a = "", x = "", i, ya, yx, gap;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.25, 0.5, 0.75, 1].forEach(function (s) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(s)) + '" x2="' + R + '" y2="' + t.f2(py(s)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(s) + 4) + '" text-anchor="end">' + t.num(s, s % 0.5 ? 2 : s % 1 ? 1 : 0) + "</text>");
      });
      [0, 100, 200, 300].forEach(function (d) { out.push('<text class="num" x="' + t.f2(px(d)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + d + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 6) + "V" + FOOT + "H" + (R + 6) + '"/>');
      for (i = 0; i <= 365; i += 5) {
        a += (a ? "L" : "M") + t.f2(px(i)) + " " + t.f2(py(left(i, v.half)));
        x += (x ? "L" : "M") + t.f2(px(i)) + " " + t.f2(py(done(i, v)));
      }
      out.push('<path fill="none" style="' + LIVE + '" stroke-width="2.2" stroke-dasharray="6 4" d="' + a + '"/>');
      out.push('<path fill="none" style="' + TUBE + '" stroke-width="2.8" d="' + x + '"/>');
      out.push('<circle class="dot" cx="' + t.f2(px(100)) + '" cy="' + t.f2(py(m.activity)) + '" r="4.5"/>');
      out.push('<circle class="dot" cx="' + t.f2(px(100)) + '" cy="' + t.f2(py(m.day)) + '" r="4.5"/>');
      ya = py(left(365, v.half)); yx = py(m.year); gap = 15 - Math.abs(ya - yx);
      if (gap > 0) { if (yx <= ya) { yx -= gap / 2; ya += gap / 2; } else { yx += gap / 2; ya -= gap / 2; } }
      gap = Math.max(ya, yx) - (FOOT - 1); if (gap > 0) { ya -= gap; yx -= gap; }
      out.push('<text class="lab" x="' + (R + 8) + '" y="' + t.f2(yx + 4) + '" text-anchor="start">' + (vi ? "chuyển hóa" : "conversion") + "</text>");
      out.push('<text class="lab" x="' + (R + 8) + '" y="' + t.f2(ya + 4) + '" text-anchor="start">' + (vi ? "hoạt tính" : "activity") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "ngày thứ" : "day") + "</text>");
      return out.join("");
    },
  };
})());
